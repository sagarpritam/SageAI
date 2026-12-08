import hashlib
import json
import secrets
from datetime import datetime, timedelta, timezone
from typing import Optional

from fastapi import APIRouter, Depends, HTTPException, Query, Request, status
from pydantic import BaseModel, EmailStr, Field
from sqlalchemy import desc, func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.cache import cache
from app.core.database import get_db
from app.core.rate_limit import limiter
from app.core.security import (
    create_access_token,
    create_refresh_token,
    get_current_user,
    hash_password,
    require_role,
)
from app.models.audit_log import AuditLog
from app.models.org_invite import OrgInvite
from app.models.organization import Organization
from app.models.scan import Scan
from app.models.user import User
from app.schemas.auth import TokenResponse
from app.schemas.user import UserOut
from app.services.audit_service import log_audit_event
from app.services.subscription import PLAN_LIMITS, get_plan
from app.utils.helpers import utc_now

router = APIRouter(prefix="/org", tags=["Organization & SaaS"])


@router.get("/plan")
@limiter.limit("60/minute")
async def get_current_plan(
    request: Request,
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Get the current organization's subscription plan details."""
    org_id = current_user["org"]
    cache_key = f"org:plan:{org_id}"
    cached = await cache.get_json(cache_key)
    if cached is not None:
        return cached

    result = await db.execute(select(Organization).where(Organization.id == org_id))
    org = result.scalar_one_or_none()
    if not org:
        raise HTTPException(status_code=404, detail="Organization not found")

    # Count scans this month
    scan_count = await db.execute(
        select(func.count(Scan.id)).where(Scan.organization_id == org.id)
    )
    total_scans = scan_count.scalar() or 0

    # Count users
    user_count = await db.execute(
        select(func.count(User.id)).where(User.organization_id == org.id)
    )
    total_users = user_count.scalar() or 0

    plan = get_plan(org.plan)

    payload = {
        "organization": org.name,
        "plan": org.plan,
        "require_verified_domains": bool(org.require_verified_domains),
        "plan_details": plan,
        "usage": {
            "scans_used": total_scans,
            "users_count": total_users,
        },
    }
    await cache.set_json(cache_key, payload, ttl_seconds=30)
    return payload


@router.get("/plans")
@limiter.limit("120/minute")
async def list_plans(request: Request):
    """List all available subscription plans."""
    return PLAN_LIMITS


@router.get("/users", response_model=list[UserOut])
@limiter.limit("60/minute")
async def list_org_users(
    request: Request,
    current_user: dict = Depends(require_role("admin")),
    db: AsyncSession = Depends(get_db),
):
    """List all users in the organization (admin only)."""
    result = await db.execute(
        select(User).where(User.organization_id == current_user["org"])
    )
    users = result.scalars().all()
    return users


@router.patch("/users/{user_id}/role")
@limiter.limit("30/minute")
async def update_user_role(
    request: Request,
    user_id: str,
    role: str,
    current_user: dict = Depends(require_role("admin")),
    db: AsyncSession = Depends(get_db),
):
    """Update a user's role (admin only)."""
    allowed_roles = ("admin", "reviewer", "lead", "member")
    if role not in allowed_roles:
        raise HTTPException(
            status_code=400,
            detail="Role must be one of 'admin', 'reviewer', 'lead', or 'member'",
        )

    result = await db.execute(
        select(User).where(
            User.id == user_id,
            User.organization_id == current_user["org"],
        )
    )
    user = result.scalar_one_or_none()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    user.role = role
    await db.commit()

    return {"message": f"User role updated to '{role}'", "user_id": user_id}


@router.get("/stats")
@limiter.limit("60/minute")
async def get_org_stats(
    request: Request,
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Get organization statistics."""
    org_id = current_user["org"]
    cache_key = f"org:stats:{org_id}"
    cached = await cache.get_json(cache_key)
    if cached is not None:
        return cached

    scan_count = await db.execute(
        select(func.count(Scan.id)).where(Scan.organization_id == org_id)
    )
    user_count = await db.execute(
        select(func.count(User.id)).where(User.organization_id == org_id)
    )

    # Risk distribution
    scans_result = await db.execute(
        select(Scan.risk_level, func.count(Scan.id))
        .where(Scan.organization_id == org_id, Scan.status == "completed")
        .group_by(Scan.risk_level)
    )
    risk_dist = {str(row[0]): int(row[1]) for row in scans_result.all()}

    payload = {
        "total_scans": scan_count.scalar() or 0,
        "total_users": user_count.scalar() or 0,
        "risk_distribution": risk_dist,
    }
    await cache.set_json(cache_key, payload, ttl_seconds=30)
    return payload


class OrgPolicyUpdate(BaseModel):
    require_verified_domains: bool = Field(
        ..., description="Enforce that only verified domains can be scanned"
    )


@router.patch("/policy")
@limiter.limit("30/minute")
async def update_org_policy(
    request: Request,
    payload: OrgPolicyUpdate,
    current_user: dict = Depends(require_role("admin")),
    db: AsyncSession = Depends(get_db),
):
    """Update organization security policy (admin only)."""
    result = await db.execute(
        select(Organization).where(Organization.id == current_user["org"])
    )
    org = result.scalar_one_or_none()
    if not org:
        raise HTTPException(status_code=404, detail="Organization not found")

    old_val = bool(org.require_verified_domains)
    org.require_verified_domains = payload.require_verified_domains
    await db.commit()
    await db.refresh(org)

    await log_audit_event(
        db=db,
        organization_id=org.id,
        user_id=current_user.get("sub"),
        action="ORG_POLICY_UPDATED",
        resource_type="policy",
        details={
            "require_verified_domains": {
                "old": old_val,
                "new": payload.require_verified_domains,
            }
        },
        ip_address=request.client.host if request.client else None,
    )

    await cache.delete(f"org:plan:{org.id}", f"org:stats:{org.id}")

    return {
        "status": "updated",
        "organization": org.name,
        "require_verified_domains": org.require_verified_domains,
    }


@router.get("/audit-logs")
@limiter.limit("60/minute")
async def list_audit_logs(
    request: Request,
    limit: int = Query(50, ge=1, le=200),
    offset: int = Query(0, ge=0),
    action: Optional[str] = None,
    current_user: dict = Depends(require_role("admin")),
    db: AsyncSession = Depends(get_db),
):
    """Retrieve audit logs strictly scoped to the organization (admin only)."""
    stmt = (
        select(AuditLog)
        .where(AuditLog.organization_id == current_user["org"])
        .order_by(desc(AuditLog.created_at))
    )
    if action:
        stmt = stmt.where(AuditLog.action == action.upper())

    stmt = stmt.offset(offset).limit(limit)
    res = await db.execute(stmt)
    entries = res.scalars().all()

    user_ids = {str(log.user_id) for log in entries if log.user_id is not None}
    email_map: dict[str, str] = {}
    if user_ids:
        user_res = await db.execute(
            select(User.id, User.email).where(
                User.id.in_(user_ids),
                User.organization_id == current_user["org"],
            )
        )
        email_map = {str(row[0]): str(row[1]) for row in user_res.all()}

    return [
        {
            "id": log.id,
            "action": log.action,
            "resource_type": log.resource_type,
            "resource_id": log.resource_id,
            "user_id": log.user_id,
            "actor_email": (
                email_map.get(str(log.user_id)) if log.user_id is not None else None
            ),
            "details": json.loads(str(log.details)) if log.details else {},
            "ip_address": log.ip_address,
            "created_at": log.created_at.isoformat() if log.created_at else None,
        }
        for log in entries
    ]


ALLOWED_ORG_ROLES = ("admin", "reviewer", "lead", "member")


class OrgInviteCreate(BaseModel):
    email: EmailStr
    role: str = Field("member", description="Role assigned to the invited user")


class OrgInviteAccept(BaseModel):
    token: str = Field(..., min_length=12)
    password: str = Field(..., min_length=8, max_length=128)


def _hash_invite_token(raw_token: str) -> str:
    return hashlib.sha256(raw_token.encode("utf-8")).hexdigest()


def _as_utc(dt: datetime) -> datetime:
    return dt if dt.tzinfo is not None else dt.replace(tzinfo=timezone.utc)


@router.get("/invites")
@limiter.limit("60/minute")
async def list_org_invites(
    request: Request,
    current_user: dict = Depends(require_role("admin")),
    db: AsyncSession = Depends(get_db),
):
    """List team invitations for the organization (admin only)."""
    result = await db.execute(
        select(OrgInvite)
        .where(OrgInvite.organization_id == current_user["org"])
        .order_by(desc(OrgInvite.created_at))
    )
    invites = result.scalars().all()
    now = utc_now()
    return [
        {
            "id": inv.id,
            "email": inv.email,
            "role": inv.role,
            "status": (
                "expired"
                if inv.status == "pending" and _as_utc(inv.expires_at) <= now
                else inv.status
            ),
            "expires_at": inv.expires_at.isoformat() if inv.expires_at else None,
            "created_at": inv.created_at.isoformat() if inv.created_at else None,
        }
        for inv in invites
    ]


@router.post("/invites", status_code=status.HTTP_201_CREATED)
@limiter.limit("20/minute")
async def create_org_invite(
    request: Request,
    payload: OrgInviteCreate,
    current_user: dict = Depends(require_role("admin")),
    db: AsyncSession = Depends(get_db),
):
    """Create a new team invitation (admin only)."""
    if payload.role not in ALLOWED_ORG_ROLES:
        raise HTTPException(
            status_code=400,
            detail="Role must be one of 'admin', 'reviewer', 'lead', or 'member'",
        )

    normalized_email = payload.email.strip().lower()
    org_id = current_user["org"]

    org_res = await db.execute(select(Organization).where(Organization.id == org_id))
    org = org_res.scalar_one_or_none()
    if not org:
        raise HTTPException(status_code=404, detail="Organization not found")

    existing_user = await db.execute(
        select(User).where(func.lower(User.email) == normalized_email)
    )
    if existing_user.scalar_one_or_none():
        raise HTTPException(
            status_code=409,
            detail="A user with this email already exists",
        )

    now = utc_now()
    existing_invite = await db.execute(
        select(OrgInvite).where(
            OrgInvite.organization_id == org_id,
            func.lower(OrgInvite.email) == normalized_email,
            OrgInvite.status == "pending",
        )
    )
    pending_inv = existing_invite.scalar_one_or_none()
    if pending_inv and _as_utc(pending_inv.expires_at) > now:
        raise HTTPException(
            status_code=409,
            detail="A pending invite already exists for this email",
        )

    user_count_res = await db.execute(
        select(func.count(User.id)).where(User.organization_id == org_id)
    )
    pending_count_res = await db.execute(
        select(func.count(OrgInvite.id)).where(
            OrgInvite.organization_id == org_id,
            OrgInvite.status == "pending",
            OrgInvite.expires_at > now,
        )
    )
    plan = get_plan(org.plan)
    max_users = plan.get("max_users", 2)
    if (user_count_res.scalar() or 0) + (pending_count_res.scalar() or 0) >= max_users:
        raise HTTPException(
            status_code=403,
            detail=f"Organization user limit ({max_users}) reached for current plan",
        )

    raw_token = f"sageinv_{secrets.token_urlsafe(24)}"
    invite = OrgInvite(
        organization_id=org_id,
        email=normalized_email,
        role=payload.role,
        token_hash=_hash_invite_token(raw_token),
        invited_by=current_user.get("sub"),
        status="pending",
        expires_at=now + timedelta(days=7),
    )
    db.add(invite)
    await db.commit()
    await db.refresh(invite)

    await log_audit_event(
        db=db,
        organization_id=org_id,
        user_id=current_user.get("sub"),
        action="ORG_INVITE_CREATED",
        resource_type="org_invite",
        resource_id=invite.id,
        details={"email": normalized_email, "role": payload.role},
        ip_address=request.client.host if request.client else None,
    )

    return {
        "id": invite.id,
        "email": invite.email,
        "role": invite.role,
        "status": invite.status,
        "expires_at": invite.expires_at.isoformat(),
        "created_at": invite.created_at.isoformat() if invite.created_at else None,
        "invite_token": raw_token,
    }


@router.delete("/invites/{invite_id}")
@limiter.limit("30/minute")
async def revoke_org_invite(
    request: Request,
    invite_id: str,
    current_user: dict = Depends(require_role("admin")),
    db: AsyncSession = Depends(get_db),
):
    """Revoke a pending organization invite (admin only)."""
    result = await db.execute(
        select(OrgInvite).where(
            OrgInvite.id == invite_id,
            OrgInvite.organization_id == current_user["org"],
        )
    )
    invite = result.scalar_one_or_none()
    if not invite:
        raise HTTPException(status_code=404, detail="Invite not found")

    if invite.status != "pending":
        raise HTTPException(
            status_code=400, detail="Only pending invites can be revoked"
        )

    invite.status = "revoked"
    await db.commit()

    await log_audit_event(
        db=db,
        organization_id=current_user["org"],
        user_id=current_user.get("sub"),
        action="ORG_INVITE_REVOKED",
        resource_type="org_invite",
        resource_id=invite.id,
        details={"email": invite.email},
        ip_address=request.client.host if request.client else None,
    )

    return {"status": "revoked", "invite_id": invite.id}


@router.post(
    "/invites/accept", response_model=TokenResponse, status_code=status.HTTP_201_CREATED
)
@limiter.limit("20/minute")
async def accept_org_invite(
    request: Request,
    payload: OrgInviteAccept,
    db: AsyncSession = Depends(get_db),
):
    """Accept an organization invite token and create the user account."""
    token_hash = _hash_invite_token(payload.token.strip())
    result = await db.execute(
        select(OrgInvite).where(OrgInvite.token_hash == token_hash)
    )
    invite = result.scalar_one_or_none()
    if not invite:
        raise HTTPException(status_code=404, detail="Invalid or unknown invite token")

    now = utc_now()
    if invite.status != "pending":
        raise HTTPException(
            status_code=400, detail=f"Invite is already {invite.status}"
        )
    if _as_utc(invite.expires_at) <= now:
        invite.status = "expired"
        await db.commit()
        raise HTTPException(status_code=400, detail="Invite token has expired")

    existing_user = await db.execute(
        select(User).where(func.lower(User.email) == invite.email.lower())
    )
    if existing_user.scalar_one_or_none():
        raise HTTPException(
            status_code=409, detail="A user with this email already exists"
        )

    user = User(
        email=invite.email,
        password_hash=hash_password(payload.password),
        organization_id=invite.organization_id,
        role=invite.role,
    )
    db.add(user)
    invite.status = "accepted"
    invite.accepted_at = now
    await db.commit()
    await db.refresh(user)

    await log_audit_event(
        db=db,
        organization_id=invite.organization_id,
        user_id=user.id,
        action="ORG_INVITE_ACCEPTED",
        resource_type="org_invite",
        resource_id=invite.id,
        details={"email": user.email, "role": user.role},
        ip_address=request.client.host if request.client else None,
    )

    await cache.delete(
        f"org:plan:{invite.organization_id}",
        f"org:stats:{invite.organization_id}",
    )

    claims = {
        "sub": user.id,
        "email": user.email,
        "org": user.organization_id,
        "role": user.role,
    }
    return TokenResponse(
        access_token=create_access_token(claims),
        refresh_token=create_refresh_token(claims),
    )
