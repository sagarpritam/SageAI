"""RFC 7643 / 7644 SCIM v2.0 Directory Sync Router for Enterprise Identity Provisioning."""

import secrets
from typing import Any, Dict, List, Optional

from fastapi import APIRouter, Depends, HTTPException, Query, Request, Response, status
from pydantic import BaseModel, Field
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.rate_limit import limiter
from app.core.security import hash_password, require_role, resolve_org_id
from app.models.benchmarks import SCIMIdentity
from app.models.role import RoleEnum
from app.models.user import User
from app.services.audit_service import log_audit_event
from app.utils.helpers import generate_uuid, utc_now

router = APIRouter(prefix="/scim/v2", tags=["Enterprise SCIM Directory Sync"])


class SCIMName(BaseModel):
    formatted: Optional[str] = None
    givenName: Optional[str] = None
    familyName: Optional[str] = None


class SCIMUserCreate(BaseModel):
    schemas: List[str] = Field(
        default_factory=lambda: ["urn:ietf:params:scim:schemas:core:2.0:User"]
    )
    externalId: Optional[str] = None
    userName: str = Field(..., min_length=3)
    displayName: Optional[str] = None
    name: Optional[SCIMName] = None
    active: bool = True
    role: Optional[str] = None


class SCIMUserPatch(BaseModel):
    schemas: Optional[List[str]] = None
    active: Optional[bool] = None
    displayName: Optional[str] = None
    role: Optional[str] = None
    Operations: Optional[List[Dict[str, Any]]] = None


def _to_scim_resource(identity: SCIMIdentity, user: Optional[User]) -> Dict[str, Any]:
    return {
        "schemas": ["urn:ietf:params:scim:schemas:core:2.0:User"],
        "id": identity.user_id,
        "externalId": identity.external_id,
        "userName": identity.user_name,
        "displayName": identity.display_name or identity.user_name,
        "active": bool(identity.active),
        "role": user.role if user else RoleEnum.MEMBER.value,
        "meta": {
            "resourceType": "User",
            "created": identity.created_at.isoformat() if identity.created_at else None,
            "lastModified": identity.updated_at.isoformat()
            if identity.updated_at
            else None,
        },
    }


@router.get("/ServiceProviderConfig")
@limiter.limit("60/minute")
async def scim_service_provider_config(
    request: Request,
    current_user: dict = Depends(require_role("admin")),
):
    """Advertise RFC 7644 SCIM v2.0 capabilities."""
    return {
        "schemas": ["urn:ietf:params:scim:schemas:core:2.0:ServiceProviderConfig"],
        "patch": {"supported": True},
        "bulk": {"supported": False, "maxOperations": 0, "maxPayloadSize": 0},
        "filter": {"supported": True, "maxResults": 200},
        "changePassword": {"supported": False},
        "sort": {"supported": False},
        "etag": {"supported": False},
        "authenticationSchemes": [
            {
                "type": "oauthbearertoken",
                "name": "OAuth Bearer Token",
                "description": "Tenant-scoped Bearer JWT or API Key",
            }
        ],
    }


@router.get("/Users")
@limiter.limit("60/minute")
async def list_scim_users(
    request: Request,
    startIndex: int = Query(default=1, ge=1),
    count: int = Query(default=50, ge=1, le=200),
    filter_expr: Optional[str] = Query(default=None, alias="filter"),
    current_user: dict = Depends(require_role("admin")),
    db: AsyncSession = Depends(get_db),
):
    """List tenant users provisioned via SCIM v2.0."""
    org_id = resolve_org_id(current_user)
    query = select(SCIMIdentity).where(SCIMIdentity.organization_id == org_id)

    if filter_expr and "userName eq" in filter_expr:
        quoted = filter_expr.split("userName eq", 1)[1].strip().strip('"').strip("'")
        query = query.where(SCIMIdentity.user_name == quoted.lower())

    count_stmt = select(func.count()).select_from(query.subquery())
    total_results = int((await db.execute(count_stmt)).scalar() or 0)

    page_query = (
        query.order_by(SCIMIdentity.created_at.desc())
        .offset(startIndex - 1)
        .limit(count)
    )
    page = (await db.execute(page_query)).scalars().all()
    user_ids = [ident.user_id for ident in page if ident.user_id]
    users_by_id: Dict[str, User] = {}
    if user_ids:
        u_rows = (
            (await db.execute(select(User).where(User.id.in_(user_ids))))
            .scalars()
            .all()
        )
        users_by_id = {u.id: u for u in u_rows}

    resources = [
        _to_scim_resource(ident, users_by_id.get(ident.user_id)) for ident in page
    ]

    return {
        "schemas": ["urn:ietf:params:scim:api:messages:2.0:ListResponse"],
        "totalResults": total_results,
        "startIndex": startIndex,
        "itemsPerPage": len(resources),
        "Resources": resources,
    }


@router.post("/Users", status_code=status.HTTP_201_CREATED)
@limiter.limit("60/minute")
async def create_scim_user(
    request: Request,
    payload: SCIMUserCreate,
    current_user: dict = Depends(require_role("admin")),
    db: AsyncSession = Depends(get_db),
):
    """Idempotently provision a user in the caller's organization via SCIM v2.0."""
    org_id = resolve_org_id(current_user)
    email = payload.userName.strip().lower()
    display = (
        payload.displayName
        or (payload.name.formatted if payload.name else None)
        or email
    )
    ext_id = payload.externalId or f"scim-{generate_uuid()[:12]}"

    valid_roles = {r.value for r in RoleEnum}
    assigned_role = (
        payload.role.lower()
        if payload.role and payload.role.lower() in valid_roles
        else RoleEnum.MEMBER.value
    )

    existing_user = (
        await db.execute(select(User).where(User.email == email))
    ).scalar_one_or_none()
    if existing_user is not None:
        if existing_user.organization_id != org_id:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="User belongs to another organization.",
            )
        user = existing_user
    else:
        user = User(
            id=generate_uuid(),
            email=email,
            password_hash=hash_password(secrets.token_urlsafe(32)),
            role=assigned_role,
            organization_id=org_id,
            created_at=utc_now(),
        )
        db.add(user)
        await db.flush()

    existing_ident = (
        await db.execute(select(SCIMIdentity).where(SCIMIdentity.user_id == user.id))
    ).scalar_one_or_none()
    if existing_ident is None:
        ident = SCIMIdentity(
            id=generate_uuid(),
            organization_id=org_id,
            user_id=user.id,
            external_id=ext_id,
            user_name=email,
            display_name=display,
            active=payload.active,
            created_at=utc_now(),
            updated_at=utc_now(),
        )
        db.add(ident)
    else:
        ident = existing_ident
        ident.external_id = ext_id
        ident.display_name = display
        ident.active = payload.active
        ident.updated_at = utc_now()

    await db.commit()
    await db.refresh(ident)

    await log_audit_event(
        db=db,
        organization_id=org_id,
        user_id=current_user.get("sub"),
        action="SCIM_USER_PROVISIONED",
        resource_type="user",
        resource_id=user.id,
        details={"email": email, "external_id": ext_id, "active": payload.active},
    )
    return _to_scim_resource(ident, user)


@router.get("/Users/{user_id}")
@limiter.limit("60/minute")
async def get_scim_user(
    request: Request,
    user_id: str,
    current_user: dict = Depends(require_role("admin")),
    db: AsyncSession = Depends(get_db),
):
    org_id = resolve_org_id(current_user)
    ident = (
        await db.execute(
            select(SCIMIdentity).where(
                SCIMIdentity.user_id == user_id,
                SCIMIdentity.organization_id == org_id,
            )
        )
    ).scalar_one_or_none()
    if not ident:
        raise HTTPException(status_code=404, detail="SCIM user not found")
    user = await db.get(User, ident.user_id)
    return _to_scim_resource(ident, user)


@router.patch("/Users/{user_id}")
@limiter.limit("60/minute")
async def patch_scim_user(
    request: Request,
    user_id: str,
    payload: SCIMUserPatch,
    current_user: dict = Depends(require_role("admin")),
    db: AsyncSession = Depends(get_db),
):
    """Update user active state, displayName, or role via SCIM v2.0 PatchOp."""
    org_id = resolve_org_id(current_user)
    ident = (
        await db.execute(
            select(SCIMIdentity).where(
                SCIMIdentity.user_id == user_id,
                SCIMIdentity.organization_id == org_id,
            )
        )
    ).scalar_one_or_none()
    if not ident:
        raise HTTPException(status_code=404, detail="SCIM user not found")

    user = await db.get(User, ident.user_id)
    if payload.active is not None:
        ident.active = payload.active
    if payload.displayName is not None:
        ident.display_name = payload.displayName
    if payload.Operations:
        for op_item in payload.Operations:
            val = op_item.get("value")
            if isinstance(val, dict):
                if "active" in val:
                    ident.active = bool(val["active"])
                if "displayName" in val:
                    ident.display_name = str(val["displayName"])
            elif str(op_item.get("path", "")).lower() == "active":
                ident.active = bool(val)

    valid_roles = {r.value for r in RoleEnum}
    if payload.role and payload.role.lower() in valid_roles and user is not None:
        user.role = payload.role.lower()

    ident.updated_at = utc_now()
    await db.commit()
    await db.refresh(ident)

    await log_audit_event(
        db=db,
        organization_id=org_id,
        user_id=current_user.get("sub"),
        action="SCIM_USER_UPDATED",
        resource_type="user",
        resource_id=ident.user_id,
        details={"active": ident.active},
    )
    return _to_scim_resource(ident, user)


@router.delete("/Users/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
@limiter.limit("60/minute")
async def delete_scim_user(
    request: Request,
    user_id: str,
    current_user: dict = Depends(require_role("admin")),
    db: AsyncSession = Depends(get_db),
):
    """Deprovision a tenant SCIM identity and remove user access."""
    org_id = resolve_org_id(current_user)
    ident = (
        await db.execute(
            select(SCIMIdentity).where(
                SCIMIdentity.user_id == user_id,
                SCIMIdentity.organization_id == org_id,
            )
        )
    ).scalar_one_or_none()
    if not ident:
        raise HTTPException(status_code=404, detail="SCIM user not found")

    user = await db.get(User, ident.user_id)
    await db.delete(ident)
    if user is not None:
        await db.delete(user)
    await db.commit()

    await log_audit_event(
        db=db,
        organization_id=org_id,
        user_id=current_user.get("sub"),
        action="SCIM_USER_DEPROVISIONED",
        resource_type="user",
        resource_id=user_id,
        details={"removed": True},
    )
    return Response(status_code=status.HTTP_204_NO_CONTENT)
