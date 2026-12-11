"""Scheduled passive recurring scan management routes."""

from datetime import datetime, timezone
from typing import Any, Dict, Optional, cast

from fastapi import APIRouter, Body, Depends, HTTPException, Query, status
from pydantic import BaseModel
from sqlalchemy import desc, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.security import require_role
from app.models.organization import Organization
from app.models.schedule import ScanSchedule
from app.services.asset_inventory.verification_service import (
    extract_target_domain,
    is_target_authorized,
)
from app.services.audit_service import log_audit_event
from app.services.schedule_service import (
    FREQUENCY_DELTAS,
    compute_next_run_at,
    dispatch_single_schedule,
    normalize_and_validate_schedule_target,
)

router = APIRouter(prefix="/schedules", tags=["Scheduled Scans"])


class CreateScheduleRequest(BaseModel):
    target: str
    frequency: str = "weekly"


class UpdateScheduleRequest(BaseModel):
    is_active: Optional[bool] = None
    frequency: Optional[str] = None


def _iso_or_none(dt: Any) -> Optional[str]:
    if dt is None:
        return None
    return dt.isoformat() if hasattr(dt, "isoformat") else str(dt)


def _serialize_schedule(s: ScanSchedule) -> Dict[str, Any]:
    return {
        "id": s.id,
        "target": s.target,
        "frequency": s.frequency,
        "is_active": bool(s.is_active),
        "scan_mode": "passive_only",
        "allow_active_probes": False,
        "run_count": int(s.run_count or 0),
        "last_run_at": _iso_or_none(s.last_run_at),
        "next_run_at": _iso_or_none(s.next_run_at),
        "created_at": _iso_or_none(s.created_at),
    }


@router.post("", status_code=status.HTTP_201_CREATED)
async def create_schedule(
    target: Optional[str] = Query(default=None),
    frequency: Optional[str] = Query(default=None),
    payload: Optional[CreateScheduleRequest] = Body(default=None),
    current_user: dict = Depends(require_role("admin")),
    db: AsyncSession = Depends(get_db),
):
    """Create a passive recurring scan schedule (admin only) with SSRF/scope checks."""
    raw_target = (payload.target if payload else None) or target or ""
    freq = (payload.frequency if payload else None) or frequency or "weekly"

    if freq not in FREQUENCY_DELTAS:
        raise HTTPException(
            status_code=400, detail="Frequency must be daily, weekly, or monthly"
        )

    try:
        normalized_target = normalize_and_validate_schedule_target(raw_target)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    org_id = current_user["org"]
    org_res = await db.execute(select(Organization).where(Organization.id == org_id))
    org = org_res.scalar_one_or_none()
    if org and getattr(org, "require_verified_domains", False):
        if not await is_target_authorized(db, org_id, normalized_target):
            domain = extract_target_domain(normalized_target)
            raise HTTPException(
                status_code=403,
                detail=(
                    f"Target domain '{domain}' is not verified. "
                    "Verify asset ownership before creating scheduled scans."
                ),
            )

    now = datetime.now(timezone.utc)
    schedule = ScanSchedule(
        target=normalized_target,
        frequency=freq,
        organization_id=org_id,
        created_by=current_user["sub"],
        is_active=True,
        next_run_at=compute_next_run_at(freq, now),
    )
    db.add(schedule)
    await db.flush()

    await log_audit_event(
        db=db,
        organization_id=org_id,
        user_id=current_user.get("sub"),
        action="SCHEDULE_CREATED",
        resource_type="schedule",
        resource_id=str(schedule.id),
        details={
            "target": normalized_target,
            "frequency": freq,
            "scan_mode": "passive_only",
        },
    )
    await db.commit()
    await db.refresh(schedule)
    return _serialize_schedule(schedule)


@router.get("")
async def list_schedules(
    current_user: dict = Depends(require_role("viewer")),
    db: AsyncSession = Depends(get_db),
):
    """List all scheduled passive scans for the organization."""
    result = await db.execute(
        select(ScanSchedule)
        .where(ScanSchedule.organization_id == current_user["org"])
        .order_by(desc(ScanSchedule.created_at))
        .limit(500)
    )
    schedules = result.scalars().all()
    return [_serialize_schedule(s) for s in schedules]


@router.patch("/{schedule_id}")
async def update_schedule(
    schedule_id: str,
    payload: UpdateScheduleRequest,
    current_user: dict = Depends(require_role("admin")),
    db: AsyncSession = Depends(get_db),
):
    """Pause, resume, or update cadence on a scheduled passive scan."""
    result = await db.execute(
        select(ScanSchedule).where(
            ScanSchedule.id == schedule_id,
            ScanSchedule.organization_id == current_user["org"],
        )
    )
    schedule = result.scalar_one_or_none()
    if not schedule:
        raise HTTPException(status_code=404, detail="Schedule not found")

    sched_row = cast(Any, schedule)
    if payload.frequency is not None:
        if payload.frequency not in FREQUENCY_DELTAS:
            raise HTTPException(
                status_code=400, detail="Frequency must be daily, weekly, or monthly"
            )
        sched_row.frequency = payload.frequency
        if sched_row.is_active or payload.is_active is True:
            sched_row.next_run_at = compute_next_run_at(payload.frequency)

    if payload.is_active is not None:
        was_active = bool(sched_row.is_active)
        sched_row.is_active = payload.is_active
        if payload.is_active and (not was_active or sched_row.next_run_at is None):
            sched_row.next_run_at = compute_next_run_at(str(sched_row.frequency))

    await log_audit_event(
        db=db,
        organization_id=current_user["org"],
        user_id=current_user.get("sub"),
        action="SCHEDULE_UPDATED",
        resource_type="schedule",
        resource_id=str(schedule.id),
        details={
            "is_active": bool(schedule.is_active),
            "frequency": str(schedule.frequency),
        },
    )
    await db.commit()
    await db.refresh(schedule)
    return _serialize_schedule(schedule)


@router.post("/{schedule_id}/trigger")
async def trigger_schedule_now(
    schedule_id: str,
    current_user: dict = Depends(require_role("admin")),
    db: AsyncSession = Depends(get_db),
):
    """Manually trigger an immediate passive scan for a schedule and advance counters."""
    result = await db.execute(
        select(ScanSchedule).where(
            ScanSchedule.id == schedule_id,
            ScanSchedule.organization_id == current_user["org"],
        )
    )
    schedule = result.scalar_one_or_none()
    if not schedule:
        raise HTTPException(status_code=404, detail="Schedule not found")

    outcome = await dispatch_single_schedule(
        db, schedule, triggered_by=current_user.get("sub"), force=True
    )
    if outcome.get("status") == "blocked":
        raise HTTPException(status_code=400, detail=outcome.get("reason"))
    if outcome.get("status") == "denied":
        raise HTTPException(status_code=403, detail=outcome.get("reason"))
    if outcome.get("status") == "quota_exceeded":
        raise HTTPException(status_code=402, detail=outcome.get("reason"))

    await db.refresh(schedule)
    return {
        **outcome,
        "schedule": _serialize_schedule(schedule),
    }


@router.delete("/{schedule_id}")
async def delete_schedule(
    schedule_id: str,
    current_user: dict = Depends(require_role("admin")),
    db: AsyncSession = Depends(get_db),
):
    """Delete a scheduled scan."""
    result = await db.execute(
        select(ScanSchedule).where(
            ScanSchedule.id == schedule_id,
            ScanSchedule.organization_id == current_user["org"],
        )
    )
    schedule = result.scalar_one_or_none()
    if not schedule:
        raise HTTPException(status_code=404, detail="Schedule not found")

    deleted_target = schedule.target
    await db.delete(schedule)
    await log_audit_event(
        db=db,
        organization_id=current_user["org"],
        user_id=current_user.get("sub"),
        action="SCHEDULE_DELETED",
        resource_type="schedule",
        resource_id=str(schedule_id),
        details={"target": deleted_target},
    )
    await db.commit()
    return {"message": "Schedule deleted"}
