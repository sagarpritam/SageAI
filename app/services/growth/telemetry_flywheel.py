"""Closed-Loop Telemetry Data Moat for Exploit Verification & SagePatch Outcomes."""

from collections import defaultdict
from typing import Any, Dict, Optional

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.growth import ExploitVerificationOutcome, PatchOutcomeFeedback
from app.utils.helpers import generate_uuid, utc_now


async def record_exploit_outcome(
    db: AsyncSession,
    org_id: str,
    vulnerability_type: str,
    severity: str = "MEDIUM",
    poc_verified: bool = False,
    is_false_positive: bool = False,
    verification_method: str = "human_triage",
    scan_id: Optional[str] = None,
    finding_id: Optional[str] = None,
    provider: str = "anthropic",
    model: str = "claude-3-7-sonnet",
) -> ExploitVerificationOutcome:
    """Persist verified exploit vs false-positive outcome into the telemetry flywheel."""
    entry = ExploitVerificationOutcome(
        id=generate_uuid(),
        organization_id=org_id,
        scan_id=scan_id,
        finding_id=finding_id,
        vulnerability_type=vulnerability_type,
        severity=severity.upper(),
        provider=provider.lower(),
        model=model,
        poc_verified=bool(poc_verified),
        is_false_positive=bool(is_false_positive),
        verification_method=verification_method,
        created_at=utc_now(),
    )
    db.add(entry)
    await db.commit()
    await db.refresh(entry)
    return entry


async def record_patch_outcome(
    db: AsyncSession,
    org_id: str,
    patch_id: str,
    vulnerability_type: str,
    sandbox_passed: bool = True,
    ci_passed: bool = False,
    merged_without_edits: bool = False,
    edited_before_merge: bool = False,
    rejected: bool = False,
    diff_lines: int = 0,
    provider: str = "anthropic",
    model: str = "claude-3-7-sonnet",
) -> PatchOutcomeFeedback:
    """Persist SagePatch CI/merge outcome telemetry for adaptive provider ranking."""
    entry = PatchOutcomeFeedback(
        id=generate_uuid(),
        organization_id=org_id,
        patch_id=patch_id,
        vulnerability_type=vulnerability_type,
        provider=provider.lower(),
        model=model,
        sandbox_passed=bool(sandbox_passed),
        ci_passed=bool(ci_passed),
        merged_without_edits=bool(merged_without_edits),
        edited_before_merge=bool(edited_before_merge),
        rejected=bool(rejected),
        diff_lines=int(diff_lines or 0),
        created_at=utc_now(),
    )
    db.add(entry)
    await db.commit()
    await db.refresh(entry)
    return entry


async def compute_flywheel_metrics(
    db: AsyncSession, org_id: Optional[str] = None
) -> Dict[str, Any]:
    """Aggregate exploit verification precision, false-positive rate, and SagePatch merge metrics."""
    exp_q = select(ExploitVerificationOutcome)
    patch_q = select(PatchOutcomeFeedback)
    if org_id:
        exp_q = exp_q.where(ExploitVerificationOutcome.organization_id == org_id)
        patch_q = patch_q.where(PatchOutcomeFeedback.organization_id == org_id)

    exp_rows = (await db.execute(exp_q)).scalars().all()
    patch_rows = (await db.execute(patch_q)).scalars().all()

    total_exp = len(exp_rows)
    fp_count = sum(1 for r in exp_rows if r.is_false_positive)
    poc_count = sum(1 for r in exp_rows if r.poc_verified and not r.is_false_positive)
    fp_rate = round(fp_count / total_exp, 4) if total_exp else 0.0
    precision = round(1.0 - fp_rate, 4) if total_exp else 1.0

    total_patches = len(patch_rows)
    clean_merges = sum(
        1 for p in patch_rows if p.merged_without_edits and not p.rejected
    )
    ci_passes = sum(1 for p in patch_rows if p.ci_passed)
    rejected_count = sum(1 for p in patch_rows if p.rejected)
    decided = (
        clean_merges
        + rejected_count
        + sum(
            1
            for p in patch_rows
            if p.edited_before_merge and not p.merged_without_edits
        )
    )
    clean_merge_rate = (
        round(clean_merges / decided, 4) if decided else (1.0 if total_patches else 0.0)
    )

    by_provider: Dict[str, Dict[str, int]] = defaultdict(
        lambda: {
            "exp_total": 0,
            "fp": 0,
            "poc": 0,
            "patch_total": 0,
            "clean_merge": 0,
            "rejected": 0,
        }
    )
    for exp_row in exp_rows:
        p = by_provider[exp_row.provider]
        p["exp_total"] += 1
        if exp_row.is_false_positive:
            p["fp"] += 1
        elif exp_row.poc_verified:
            p["poc"] += 1

    for patch_row in patch_rows:
        p = by_provider[patch_row.provider]
        p["patch_total"] += 1
        if patch_row.merged_without_edits and not patch_row.rejected:
            p["clean_merge"] += 1
        if patch_row.rejected:
            p["rejected"] += 1

    leaderboard = []
    for prov, stats in by_provider.items():
        p_fp = stats["fp"] / stats["exp_total"] if stats["exp_total"] else 0.0
        p_prec = 1.0 - p_fp
        p_merge = (
            stats["clean_merge"] / stats["patch_total"] if stats["patch_total"] else 1.0
        )
        score = round((0.6 * p_prec + 0.4 * p_merge), 4)
        leaderboard.append(
            {
                "provider": prov,
                "precision": round(p_prec, 4),
                "false_positive_rate": round(p_fp, 4),
                "clean_merge_rate": round(p_merge, 4),
                "routing_score": score,
                "samples": stats["exp_total"] + stats["patch_total"],
            }
        )

    leaderboard.sort(key=lambda x: (x["routing_score"], x["samples"]), reverse=True)
    return {
        "exploit_telemetry": {
            "total_evaluated": total_exp,
            "poc_verified": poc_count,
            "false_positives": fp_count,
            "false_positive_rate": fp_rate,
            "precision": precision,
        },
        "patch_telemetry": {
            "total_feedback": total_patches,
            "ci_passed": ci_passes,
            "merged_without_edits": clean_merges,
            "rejected": rejected_count,
            "clean_merge_rate": clean_merge_rate,
        },
        "provider_leaderboard": leaderboard,
    }


async def recommend_provider_for_task(
    db: AsyncSession,
    default_provider: str = "anthropic",
    min_samples: int = 3,
) -> str:
    """Select the highest-scoring LLM provider once closed-loop telemetry crosses min_samples."""
    summary = await compute_flywheel_metrics(db)
    candidates = [
        item
        for item in summary["provider_leaderboard"]
        if item["samples"] >= min_samples
    ]
    if not candidates:
        return default_provider
    return candidates[0]["provider"]
