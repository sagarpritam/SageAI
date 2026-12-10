"""Phase 4 Growth Engine API Routes (Public Security Badges & Closed-Loop Telemetry Moat)."""

from typing import Optional

from fastapi import APIRouter, Depends, HTTPException, Request, Response, status
from pydantic import BaseModel, Field
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.cache import cache
from app.core.database import get_db
from app.core.rate_limit import limiter
from app.core.security import get_current_user, resolve_org_id
from app.models.growth import RepoSecurityGrade
from app.models.remediation_patch import PatchStatus, RemediationPatch
from app.models.scan import Scan
from app.services.growth.badge_service import compute_security_grade, render_badge_svg
from app.services.growth.telemetry_flywheel import (
    compute_flywheel_metrics,
    record_exploit_outcome,
    record_patch_outcome,
)

router = APIRouter(tags=["Growth & Telemetry Flywheel"])


class ExploitOutcomeRequest(BaseModel):
    vulnerability_type: str = Field(..., min_length=2)
    severity: str = Field(default="MEDIUM")
    poc_verified: bool = Field(default=True)
    is_false_positive: bool = Field(default=False)
    verification_method: str = Field(default="sandbox_taint")
    scan_id: Optional[str] = None
    finding_id: Optional[str] = None
    provider: str = Field(default="anthropic")
    model: str = Field(default="claude-3-7-sonnet")


class PatchOutcomeRequest(BaseModel):
    patch_id: str = Field(..., min_length=2)
    ci_passed: bool = Field(default=True)
    merged_without_edits: bool = Field(default=False)
    edited_before_merge: bool = Field(default=False)
    rejected: bool = Field(default=False)
    provider: str = Field(default="anthropic")
    model: str = Field(default="claude-3-7-sonnet")


def _svg_response(svg_body: str, max_age: int = 300) -> Response:
    return Response(
        content=svg_body,
        media_type="image/svg+xml",
        headers={"Cache-Control": f"public, max-age={max_age}"},
    )


@router.get("/badge/scan/{share_token}.svg")
@router.get("/badge/scan/{share_token}")
@limiter.limit("120/minute")
async def get_scan_security_badge(
    request: Request,
    share_token: str,
    db: AsyncSession = Depends(get_db),
):
    """Public SVG security badge derived strictly from a shared scan token."""
    clean_token = share_token.removesuffix(".svg")
    cache_key = f"badge:scan:{clean_token}"
    cached_svg = await cache.get_json(cache_key)
    if isinstance(cached_svg, str):
        return _svg_response(cached_svg)

    res = await db.execute(select(Scan).where(Scan.share_token == clean_token))
    scan = res.scalar_one_or_none()
    from app.routers.scan_routes import is_share_token_active

    if not scan or not is_share_token_active(scan):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Shared scan badge not found.",
        )

    findings = scan.get_findings() or []
    crit = sum(1 for f in findings if str(f.get("severity", "")).lower() == "critical")
    high = sum(1 for f in findings if str(f.get("severity", "")).lower() == "high")
    med = sum(1 for f in findings if str(f.get("severity", "")).lower() == "medium")
    grade, score, color = compute_security_grade(
        risk_score=float(scan.risk_score or 0.0),
        critical_count=crit,
        high_count=high,
        medium_count=med,
    )
    svg = render_badge_svg(
        label="SageAI Security",
        value=f"Grade {grade} · {score}/100",
        color=color,
    )
    await cache.set_json(cache_key, svg, ttl_seconds=300)
    return _svg_response(svg)


@router.get("/badge/repo/{owner}/{repo}.svg")
@router.get("/badge/repo/{owner}/{repo}")
@limiter.limit("120/minute")
async def get_repo_security_badge(
    request: Request,
    owner: str,
    repo: str,
    db: AsyncSession = Depends(get_db),
):
    """Public SVG security badge for a repository verified via SageAI CI Gate."""
    clean_repo = f"{owner}/{repo.removesuffix('.svg')}"
    cache_key = f"badge:repo:{clean_repo}"
    cached = await cache.get_json(cache_key)
    if isinstance(cached, dict) and isinstance(cached.get("svg"), str):
        return _svg_response(cached["svg"], max_age=int(cached.get("max_age", 300)))

    row = await db.get(RepoSecurityGrade, clean_repo)
    if not row:
        svg = render_badge_svg(
            label="SageAI Security",
            value="Scan Free",
            color="#059669",
        )
        await cache.set_json(cache_key, {"svg": svg, "max_age": 60}, ttl_seconds=60)
        return _svg_response(svg, max_age=60)

    color = (
        "#10b981"
        if row.grade.startswith("A")
        else (
            "#eab308"
            if row.grade == "B"
            else ("#f97316" if row.grade == "C" else "#ef4444")
        )
    )
    svg = render_badge_svg(
        label="SageAI Verified",
        value=f"Grade {row.grade} · {row.score}/100",
        color=color,
    )
    await cache.set_json(cache_key, {"svg": svg, "max_age": 300}, ttl_seconds=300)
    return _svg_response(svg)


@router.get("/growth/flywheel")
async def get_growth_flywheel_metrics(
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Return tenant-scoped verified exploit & SagePatch outcome telemetry scorecard."""
    org_id = resolve_org_id(current_user)
    tenant_metrics = await compute_flywheel_metrics(db, org_id=org_id)
    global_metrics = await compute_flywheel_metrics(db, org_id=None)
    return {
        "organization_id": org_id,
        "tenant": tenant_metrics,
        "provider_leaderboard": global_metrics["provider_leaderboard"],
    }


@router.post("/growth/flywheel/exploit", status_code=status.HTTP_201_CREATED)
async def submit_exploit_outcome(
    payload: ExploitOutcomeRequest,
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Record PoC verification or false-positive outcome into the telemetry flywheel."""
    org_id = resolve_org_id(current_user)
    row = await record_exploit_outcome(
        db=db,
        org_id=org_id,
        vulnerability_type=payload.vulnerability_type,
        severity=payload.severity,
        poc_verified=payload.poc_verified,
        is_false_positive=payload.is_false_positive,
        verification_method=payload.verification_method,
        scan_id=payload.scan_id,
        finding_id=payload.finding_id,
        provider=payload.provider,
        model=payload.model,
    )
    return {"status": "recorded", "outcome_id": row.id}


@router.post("/growth/flywheel/patch-outcome", status_code=status.HTTP_201_CREATED)
async def submit_patch_outcome(
    payload: PatchOutcomeRequest,
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Record CI pass and merge outcome for a tenant-owned SagePatch remediation."""
    org_id = resolve_org_id(current_user)
    res = await db.execute(
        select(RemediationPatch).where(
            RemediationPatch.id == payload.patch_id,
            RemediationPatch.organization_id == org_id,
        )
    )
    patch = res.scalar_one_or_none()
    if not patch:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Remediation patch not found or unauthorized.",
        )

    if payload.merged_without_edits and not payload.rejected:
        patch.status = PatchStatus.applied

    row = await record_patch_outcome(
        db=db,
        org_id=org_id,
        patch_id=patch.id,
        vulnerability_type=patch.vulnerability_type,
        sandbox_passed=bool(patch.sandbox_passed),
        ci_passed=payload.ci_passed,
        merged_without_edits=payload.merged_without_edits,
        edited_before_merge=payload.edited_before_merge,
        rejected=payload.rejected,
        diff_lines=int(patch.lines_changed or 0),
        provider=payload.provider,
        model=payload.model,
    )
    return {
        "status": "recorded",
        "feedback_id": row.id,
        "patch_status": patch.status.value,
    }
