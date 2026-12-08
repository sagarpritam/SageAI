from typing import Literal

from fastapi import APIRouter, Depends, Request
from pydantic import BaseModel, EmailStr, Field
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.cache import cache
from app.core.database import get_db
from app.core.rate_limit import limiter
from app.core.security import get_current_user
from app.services.audit_service import log_audit_event

router = APIRouter(prefix="/email-reports", tags=["Email"])

_EMAIL_CONFIG_TTL_SECONDS = 30 * 24 * 60 * 60  # 30 days


class EmailReportConfig(BaseModel):
    recipients: list[EmailStr] = Field(default_factory=list, max_length=25)
    frequency: Literal["daily", "weekly", "biweekly", "monthly"] = "weekly"
    enabled: bool = False
    format: Literal["pdf", "csv", "json"] = "pdf"


def _config_cache_key(current_user: dict) -> str:
    org_id = current_user.get("org", "default")
    user_id = current_user.get("sub", "user")
    return f"email_config:{org_id}:{user_id}"


@router.get("/config", response_model=EmailReportConfig)
@limiter.limit("60/minute")
async def get_email_config(
    request: Request,
    current_user: dict = Depends(get_current_user),
):
    """Fetch the user's scheduled email report configuration."""
    cached = await cache.get_json(_config_cache_key(current_user))
    if isinstance(cached, dict):
        return EmailReportConfig.model_validate(cached)

    return EmailReportConfig()


@router.post("/config", response_model=EmailReportConfig)
@limiter.limit("30/minute")
async def save_email_config(
    request: Request,
    payload: EmailReportConfig,
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Validate and save the user's scheduled email report configuration."""
    normalized = EmailReportConfig(
        recipients=sorted({str(r).lower() for r in payload.recipients}),
        frequency=payload.frequency,
        enabled=payload.enabled,
        format=payload.format,
    )
    await cache.set_json(
        _config_cache_key(current_user),
        normalized.model_dump(mode="json"),
        ttl_seconds=_EMAIL_CONFIG_TTL_SECONDS,
    )

    await log_audit_event(
        db=db,
        organization_id=current_user["org"],
        user_id=current_user.get("sub"),
        action="EMAIL_REPORT_CONFIG_UPDATED",
        resource_type="email_report_config",
        details={
            "frequency": normalized.frequency,
            "enabled": normalized.enabled,
            "format": normalized.format,
            "recipients_count": len(normalized.recipients),
        },
        ip_address=request.client.host if request.client else None,
    )

    return normalized
