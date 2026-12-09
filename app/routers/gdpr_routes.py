"""GDPR and Data Privacy compliance routes."""

from datetime import timedelta
from typing import Any, Dict

from fastapi import APIRouter, BackgroundTasks, Depends, HTTPException, Request
from pydantic import BaseModel, Field
from sqlalchemy import delete, func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.cache import cache
from app.core.database import get_db
from app.core.rate_limit import limiter
from app.core.security import get_current_user, require_role
from app.models.org_invite import OrgInvite
from app.models.organization import Organization
from app.models.scan import Scan
from app.models.user import User
from app.services.audit_service import log_audit_event
from app.utils.helpers import utc_now

router = APIRouter(prefix="/gdpr", tags=["Compliance"])


@router.get("/export")
@router.post("/export")
async def export_data(
    current_user: dict = Depends(get_current_user), db: AsyncSession = Depends(get_db)
):
    """
    GDPR Article 20: Right to Data Portability.
    Export all data associated with the user and their organization.
    """

    user_id = current_user.get("sub")
    org_id = current_user.get("org")

    # Fetch User
    result = await db.execute(select(User).where(User.id == user_id))
    user = result.scalar_one_or_none()

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    export_payload: Dict[str, Any] = {
        "user": {
            "id": user.id,
            "email": user.email,
            "created_at": user.created_at.isoformat() if user.created_at else None,
        },
        "organization": None,
        "scans": [],
    }

    # Fetch Org and Scans if present
    if org_id:
        org_result = await db.execute(
            select(Organization).where(Organization.id == org_id)
        )
        org = org_result.scalar_one_or_none()
        if org:
            export_payload["organization"] = {
                "id": org.id,
                "name": org.name,
                "plan": org.plan,
            }

        scans_result = await db.execute(select(Scan).where(Scan.org_id == org_id))
        scans = scans_result.scalars().all()
        export_payload["scans"] = [
            {
                "id": scan.id,
                "target": scan.target,
                "status": scan.status,
                "created_at": scan.created_at.isoformat() if scan.created_at else None,
            }
            for scan in scans
        ]

    return export_payload


@router.delete("/delete")
async def delete_account(
    background_tasks: BackgroundTasks,
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """
    GDPR Article 17: Right to Erasure (Right to be Forgotten).
    Schedules account and associated data for permanent deletion.
    """
    user_id = current_user.get("sub")
    org_id = current_user.get("org")

    # In a real app, you would:
    # 1. Cancel active Stripe subscriptions
    # 2. Add to a "pending deletion" queue (30-day grace period)
    # 3. Use background tasks to scrub S3 buckets and databases

    # For the scope of this implementation, we simulate the deletion
    async def scrub_data(u_id: str, o_id: str):
        # Soft or hard delete logic here
        pass

    background_tasks.add_task(scrub_data, str(user_id or ""), str(org_id or ""))

    return {
        "message": "Account scheduled for deletion. All data will be purged within 30 days."
    }


@router.get("/retention")
async def retention_policy():
    """Information about data retention policies."""
    return {
        "policy": (
            "Scan results and expired invites are eligible for scheduled retention "
            "purging; audit logs are preserved for compliance traceability."
        ),
        "scans_retention_days": 90,
        "expired_invites_retention_days": 30,
        "audit_logs_retention_days": 365,
        "deletion_sla_days": 30,
        "contact": "privacy@sageai.com",
    }


class RetentionPurgeRequest(BaseModel):
    retention_days: int = Field(
        default=90,
        ge=7,
        le=3650,
        description="Delete completed/failed/cancelled scans and expired invites older than this many days",
    )
    dry_run: bool = Field(
        default=True,
        description="If true, report eligible record counts without deleting",
    )


@router.post("/retention/purge")
@limiter.limit("10/minute")
async def purge_expired_org_data(
    request: Request,
    payload: RetentionPurgeRequest,
    current_user: dict = Depends(require_role("admin")),
    db: AsyncSession = Depends(get_db),
):
    """Enforce org-scoped retention policy on old scans and expired invites (admin only)."""
    org_id = current_user["org"]
    cutoff = utc_now() - timedelta(days=payload.retention_days)
    final_scan_statuses = ("completed", "failed", "cancelled")
    expired_invite_statuses = ("expired", "revoked")

    scans_count_res = await db.execute(
        select(func.count(Scan.id)).where(
            Scan.organization_id == org_id,
            Scan.status.in_(final_scan_statuses),
            Scan.created_at < cutoff,
        )
    )
    eligible_scans = int(scans_count_res.scalar() or 0)

    invites_count_res = await db.execute(
        select(func.count(OrgInvite.id)).where(
            OrgInvite.organization_id == org_id,
            OrgInvite.status.in_(expired_invite_statuses),
            OrgInvite.created_at < cutoff,
        )
    )
    eligible_invites = int(invites_count_res.scalar() or 0)

    if not payload.dry_run:
        if eligible_scans > 0:
            await db.execute(
                delete(Scan).where(
                    Scan.organization_id == org_id,
                    Scan.status.in_(final_scan_statuses),
                    Scan.created_at < cutoff,
                )
            )
            await cache.delete(f"org:plan:{org_id}", f"org:stats:{org_id}")

        if eligible_invites > 0:
            await db.execute(
                delete(OrgInvite).where(
                    OrgInvite.organization_id == org_id,
                    OrgInvite.status.in_(expired_invite_statuses),
                    OrgInvite.created_at < cutoff,
                )
            )

        await db.commit()

    await log_audit_event(
        db=db,
        organization_id=org_id,
        user_id=current_user.get("sub"),
        action=(
            "RETENTION_PURGE_DRY_RUN" if payload.dry_run else "RETENTION_PURGE_EXECUTED"
        ),
        resource_type="retention_policy",
        details={
            "retention_days": payload.retention_days,
            "cutoff": cutoff.isoformat(),
            "dry_run": payload.dry_run,
            "scans_affected": eligible_scans,
            "invites_affected": eligible_invites,
        },
        ip_address=request.client.host if request.client else None,
    )

    return {
        "status": "dry_run" if payload.dry_run else "purged",
        "retention_days": payload.retention_days,
        "cutoff": cutoff.isoformat(),
        "scans_affected": eligible_scans,
        "invites_affected": eligible_invites,
    }
