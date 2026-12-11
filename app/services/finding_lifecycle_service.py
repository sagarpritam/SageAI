"""Phase 4 Finding Lifecycle Service.

Centralizes:
1. Cross-rescan fingerprint lifecycle continuity:
   - Carries forward `false_positive` / `accepted_risk` triage states and notes
     within the same organization (`organization_id`) only.
   - Automatically transitions previously `fixed` findings back to `reopened`
     when detected again on a subsequent scan.
2. Consistent status transitions shared across single-finding and bulk triage APIs.
"""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Any, Dict, List, Optional, Tuple

from sqlalchemy import delete, desc, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.finding import Finding, FindingStatus
from app.models.scan import Scan

CARRY_FORWARD_STATUSES = (
    FindingStatus.false_positive,
    FindingStatus.accepted_risk,
)

RESOLVED_STATUSES = (
    FindingStatus.fixed,
    FindingStatus.accepted_risk,
    FindingStatus.false_positive,
)

UNRESOLVED_STATUSES = (
    FindingStatus.new,
    FindingStatus.in_progress,
    FindingStatus.reopened,
)


def validate_finding_status(raw_status: str) -> FindingStatus:
    """Parse and validate a lifecycle status string."""
    try:
        return FindingStatus(raw_status.lower().strip())
    except ValueError as exc:
        valid_statuses = [s.value for s in FindingStatus]
        raise ValueError(
            f"Invalid finding status '{raw_status}'. Allowed: {valid_statuses}"
        ) from exc


def apply_finding_status_transition(
    finding: Finding,
    new_status: FindingStatus,
    *,
    assigned_to: Optional[str] = None,
    notes: Optional[str] = None,
    now: Optional[datetime] = None,
) -> str:
    """Apply validated status, assignee, notes, and resolved_at transitions; return old status."""
    old_status = (
        finding.status.value
        if hasattr(finding.status, "value")
        else str(finding.status)
    )
    finding.status = new_status
    if assigned_to is not None:
        finding.assigned_to = assigned_to
    if notes is not None:
        finding.notes = notes

    current_time = now or datetime.now(timezone.utc)
    if new_status in RESOLVED_STATUSES:
        finding.resolved_at = current_time
    elif new_status in UNRESOLVED_STATUSES:
        finding.resolved_at = None
    return old_status


async def persist_findings_with_lifecycle(
    db: AsyncSession,
    *,
    scan_id: str,
    organization_id: str,
    target: str,
    findings_data: List[Dict[str, Any]],
    now: Optional[datetime] = None,
) -> Tuple[List[Finding], Dict[str, int]]:
    """Persist scan findings idempotently while applying tenant-scoped rescan lifecycle continuity."""
    await db.execute(delete(Finding).where(Finding.scan_id == scan_id))

    if not findings_data:
        return [], {"total": 0, "carried_forward": 0, "reopened": 0, "new": 0}

    new_rows = [
        Finding.from_scan_result(scan_id, target, item) for item in findings_data
    ]
    fingerprints = sorted({row.fingerprint for row in new_rows if row.fingerprint})

    prior_by_fp: Dict[str, Finding] = {}
    if fingerprints:
        prior_stmt = (
            select(Finding)
            .join(Scan, Finding.scan_id == Scan.id)
            .where(
                Scan.organization_id == organization_id,
                Scan.id != scan_id,
                Finding.fingerprint.in_(fingerprints),
            )
            .order_by(desc(Finding.created_at))
        )
        prior_rows = (await db.execute(prior_stmt)).scalars().all()
        for prev in prior_rows:
            fp = prev.fingerprint
            if not fp or fp in prior_by_fp:
                continue
            prior_by_fp[fp] = prev

    carried_forward = 0
    reopened = 0
    new_count = 0
    current_time = now or datetime.now(timezone.utc)

    for row in new_rows:
        prior_match = prior_by_fp.get(row.fingerprint or "")
        if prior_match is not None:
            prev_status = (
                prior_match.status
                if isinstance(prior_match.status, FindingStatus)
                else FindingStatus(str(prior_match.status))
            )
            if prev_status in CARRY_FORWARD_STATUSES:
                row.status = prev_status
                row.assigned_to = prior_match.assigned_to
                row.resolved_at = prior_match.resolved_at or current_time
                prev_tag = f"[Carried forward from scan {str(prior_match.scan_id)[:8]}]"
                row.notes = (
                    f"{prior_match.notes} {prev_tag}".strip()
                    if prior_match.notes
                    else prev_tag
                )
                carried_forward += 1
            elif prev_status == FindingStatus.fixed:
                row.status = FindingStatus.reopened
                row.assigned_to = prior_match.assigned_to
                row.resolved_at = None
                reopen_tag = (
                    f"[Reopened regression: previously marked fixed on scan "
                    f"{str(prior_match.scan_id)[:8]}]"
                )
                row.notes = (
                    f"{prior_match.notes} {reopen_tag}".strip()
                    if prior_match.notes
                    else reopen_tag
                )
                reopened += 1
            else:
                new_count += 1
        else:
            new_count += 1
        db.add(row)

    stats = {
        "total": len(new_rows),
        "carried_forward": carried_forward,
        "reopened": reopened,
        "new": new_count,
    }
    return new_rows, stats
