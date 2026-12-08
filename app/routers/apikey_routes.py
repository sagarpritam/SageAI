"""API Key management routes."""

import secrets

from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.rate_limit import limiter
from app.core.security import require_role
from app.models.api_key import APIKey
from app.services.audit_service import log_audit_event

router = APIRouter(prefix="/api-keys", tags=["API Keys"])


@router.post("")
@limiter.limit("10/minute")
async def create_api_key(
    request: Request,
    name: str,
    current_user: dict = Depends(require_role("admin")),
    db: AsyncSession = Depends(get_db),
):
    """Create a new API key (admin only). The key is shown only once."""
    raw_key = f"sageai_{secrets.token_urlsafe(32)}"

    api_key = APIKey(
        key=raw_key,
        name=name,
        organization_id=current_user["org"],
        created_by=current_user["sub"],
    )
    db.add(api_key)
    await db.commit()

    await log_audit_event(
        db=db,
        organization_id=current_user["org"],
        user_id=current_user.get("sub"),
        action="API_KEY_CREATED",
        resource_type="api_key",
        resource_id=api_key.id,
        details={"name": name, "key_preview": raw_key[:10] + "..."},
        ip_address=request.client.host if request.client else None,
    )

    return {
        "id": api_key.id,
        "name": name,
        "key": raw_key,
        "message": "Save this key — it won't be shown again.",
    }


@router.get("")
@limiter.limit("60/minute")
async def list_api_keys(
    request: Request,
    current_user: dict = Depends(require_role("admin")),
    db: AsyncSession = Depends(get_db),
):
    """List all API keys for the organization (admin only)."""
    result = await db.execute(
        select(APIKey).where(APIKey.organization_id == current_user["org"]).limit(500)
    )
    keys = result.scalars().all()

    return [
        {
            "id": k.id,
            "name": k.name,
            "key_preview": k.key[:10] + "...",
            "is_active": k.is_active,
            "last_used_at": k.last_used_at,
            "created_at": k.created_at,
        }
        for k in keys
    ]


@router.delete("/{key_id}")
@limiter.limit("30/minute")
async def revoke_api_key(
    request: Request,
    key_id: str,
    current_user: dict = Depends(require_role("admin")),
    db: AsyncSession = Depends(get_db),
):
    """Revoke an API key (admin only)."""
    result = await db.execute(
        select(APIKey).where(
            APIKey.id == key_id, APIKey.organization_id == current_user["org"]
        )
    )
    key = result.scalar_one_or_none()
    if not key:
        raise HTTPException(status_code=404, detail="API key not found")

    key.is_active = False
    await db.commit()

    await log_audit_event(
        db=db,
        organization_id=current_user["org"],
        user_id=current_user.get("sub"),
        action="API_KEY_REVOKED",
        resource_type="api_key",
        resource_id=key.id,
        details={"name": key.name},
        ip_address=request.client.host if request.client else None,
    )

    return {"message": "API key revoked", "id": key_id}
