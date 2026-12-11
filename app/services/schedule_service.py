"""Scheduled passive recurring scan service with SSRF, quota, and audit controls."""

from __future__ import annotations

import logging
import re
from datetime import datetime, timedelta, timezone
from typing import Any, Dict, List, Optional, cast

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.ssrf import validate_public_url
from app.models.organization import Organization
from app.models.scan import Scan
from app.models.schedule import ScanSchedule
from app.services.asset_inventory.verification_service import (
    extract_target_domain,
    is_target_authorized,
)
from app.services.audit_service import log_audit_event
from app.services.subscription import check_scan_limit, get_plan
from app.services.worker.fleet_manager import fleet_manager

logger = logging.getLogger("SageAI.schedules")

FREQUENCY_DELTAS: Dict[str, timedelta] = {
    "daily": timedelta(days=1),
    "weekly": timedelta(days=7),
    "monthly": timedelta(days=30),
}

_SCHEME_PREFIX_RE = re.compile(r"^[a-zA-Z][a-zA-Z0-9+.-]*:(?!\d+(?:$|/|:|\?|#))")


def _utc_now(now: Optional[datetime] = None) -> datetime:
    current = now or datetime.now(timezone.utc)
    if current.tzinfo is None:
        return current.replace(tzinfo=timezone.utc)
    return current


def compute_next_run_at(
    frequency: str, from_time: Optional[datetime] = None
) -> datetime:
    """Compute next scheduled execution timestamp from `from_time`."""
    delta = FREQUENCY_DELTAS.get(frequency)
    if delta is None:
        raise ValueError("Frequency must be daily, weekly, or monthly")
    return _utc_now(from_time) + delta


def normalize_and_validate_schedule_target(raw_target: str) -> str:
    """Normalize a domain/URL target and fail closed on private/unsafe SSRF targets."""
    cleaned = (raw_target or "").strip()
    if not cleaned:
        raise ValueError("Schedule target is required")

    if "://" not in cleaned and not _SCHEME_PREFIX_RE.match(cleaned):
        cleaned = f"https://{cleaned}"

    if not cleaned.startswith(("http://", "https://")):
        raise ValueError("Target must be a valid HTTP or HTTPS URL or public domain")

    is_safe, error_msg = validate_public_url(cleaned)
    if not is_safe:
        raise ValueError(f"Target URL is not permitted for scheduling: {error_msg}")
    return cleaned


async def dispatch_single_schedule(
    db: AsyncSession,
    schedule: ScanSchedule,
    *,
    triggered_by: Optional[str] = None,
    now: Optional[datetime] = None,
    force: bool = False,
) -> Dict[str, Any]:
    """Safely trigger one passive recurring scan for `schedule`.

    Always forces `allow_active_probes=False`, re-validates SSRF & org scope
    at execution time, enforces monthly plan quotas, and advances schedule state.
    """
    current_time = _utc_now(now)
    sched_row = cast(Any, schedule)
    org_id = str(sched_row.organization_id)

    try:
        normalized_target = normalize_and_validate_schedule_target(
            str(sched_row.target)
        )
    except ValueError as exc:
        sched_row.is_active = False
        await log_audit_event(
            db=db,
            organization_id=org_id,
            user_id=triggered_by,
            action="SCHEDULE_BLOCKED",
            resource_type="schedule",
            resource_id=str(sched_row.id),
            details={"target": sched_row.target, "reason": str(exc)},
        )
        await db.commit()
        return {
            "schedule_id": sched_row.id,
            "status": "blocked",
            "reason": str(exc),
        }

    is_authorized = await is_target_authorized(db, org_id, normalized_target)
    target_domain = extract_target_domain(normalized_target)

    org_res = await db.execute(select(Organization).where(Organization.id == org_id))
    org = org_res.scalar_one_or_none()

    if org and getattr(org, "require_verified_domains", False) and not is_authorized:
        reason = (
            f"Target domain '{target_domain}' is not verified. "
            "Verify asset ownership before running scheduled scans."
        )
        await log_audit_event(
            db=db,
            organization_id=org_id,
            user_id=triggered_by,
            action="SCHEDULE_DENIED",
            resource_type="schedule",
            resource_id=str(schedule.id),
            details={"target": normalized_target, "reason": reason},
        )
        await db.commit()
        return {
            "schedule_id": schedule.id,
            "status": "denied",
            "reason": reason,
        }

    if org:
        month_start = current_time.replace(
            day=1, hour=0, minute=0, second=0, microsecond=0
        )
        cnt_res = await db.execute(
            select(func.count(Scan.id)).where(
                Scan.organization_id == org.id,
                Scan.created_at >= month_start,
            )
        )
        current_scans = int(cnt_res.scalar() or 0)
        if not check_scan_limit(str(org.plan or "free"), current_scans):
            max_scans = get_plan(str(org.plan or "free"))["max_scans_per_month"]
            reason = (
                f"Monthly scan limit reached ({current_scans}/{max_scans}). "
                "Upgrade plan to resume scheduled scans."
            )
            await log_audit_event(
                db=db,
                organization_id=org_id,
                user_id=triggered_by,
                action="SCHEDULE_QUOTA_SKIPPED",
                resource_type="schedule",
                resource_id=str(schedule.id),
                details={"target": normalized_target, "reason": reason},
            )
            await db.commit()
            return {
                "schedule_id": schedule.id,
                "status": "quota_exceeded",
                "reason": reason,
            }

    if force:
        idempotency_key = (
            f"sched-{str(schedule.id)[:12]}-manual-{int(current_time.timestamp())}"
        )
    else:
        slot = current_time.strftime("%Y%m%d%H%M")[:11]
        idempotency_key = f"sched-{str(schedule.id)[:12]}-{slot}"
        existing = await fleet_manager.check_idempotency(db, org_id, idempotency_key)
        if existing:
            return {
                "schedule_id": schedule.id,
                "scan_id": existing.id,
                "status": "already_dispatched",
                "allow_active_probes": False,
            }

    scan = Scan(
        target=normalized_target,
        user_id=triggered_by or schedule.created_by,
        organization_id=org_id,
        status="queued",
        scan_type="scheduled_passive",
        stage="queued",
        progress=0,
        is_authorized=is_authorized,
        idempotency_key=idempotency_key,
    )
    db.add(scan)
    await db.flush()

    sched_row.run_count = int(sched_row.run_count or 0) + 1
    sched_row.last_run_at = current_time
    sched_row.next_run_at = compute_next_run_at(str(sched_row.frequency), current_time)

    await log_audit_event(
        db=db,
        organization_id=org_id,
        user_id=str(triggered_by or sched_row.created_by),
        action="SCHEDULE_DISPATCHED",
        resource_type="schedule",
        resource_id=str(sched_row.id),
        details={
            "scan_id": scan.id,
            "target": normalized_target,
            "scan_mode": "passive_only",
            "allow_active_probes": False,
            "trigger": "manual" if force else "beat",
        },
    )
    await db.commit()

    dispatch_meta = await fleet_manager.dispatch_scan(
        db=db,
        scan_id=str(scan.id),
        target=normalized_target,
        org_id=org_id,
        scan_type="scheduled_passive",
        idempotency_key=idempotency_key,
        deep_scan=False,
        allow_active_probes=False,
    )
    return {
        "schedule_id": schedule.id,
        "scan_id": scan.id,
        "status": "dispatched",
        "scan_mode": "passive_only",
        "allow_active_probes": False,
        "execution_mode": dispatch_meta.get("execution_mode", "queued"),
        "next_run_at": schedule.next_run_at.isoformat(),
    }


async def dispatch_due_schedules(
    db: AsyncSession,
    *,
    now: Optional[datetime] = None,
    limit: int = 50,
) -> Dict[str, Any]:
    """Find and dispatch all due active passive recurring schedules."""
    current_time = _utc_now(now)
    stmt = (
        select(ScanSchedule)
        .where(
            ScanSchedule.is_active == True,  # noqa: E712
            (ScanSchedule.next_run_at.is_(None))
            | (ScanSchedule.next_run_at <= current_time),
        )
        .order_by(ScanSchedule.next_run_at.asc())
        .limit(limit)
    )
    due_schedules = list((await db.execute(stmt)).scalars().all())

    results: List[Dict[str, Any]] = []
    dispatched = 0
    for sched in due_schedules:
        outcome = await dispatch_single_schedule(
            db, sched, now=current_time, force=False
        )
        results.append(outcome)
        if outcome.get("status") == "dispatched":
            dispatched += 1

    return {
        "due_count": len(due_schedules),
        "dispatched": dispatched,
        "skipped": len(due_schedules) - dispatched,
        "results": results,
    }
