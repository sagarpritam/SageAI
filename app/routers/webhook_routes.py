import asyncio
import hashlib
import hmac
import json
import logging
import secrets

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.security import require_role
from app.core.ssrf import (
    create_safe_async_client,
)
from app.core.ssrf import (
    is_restricted_ip as _is_restricted_ip,  # noqa: F401
)
from app.core.ssrf import (
    validate_public_url as is_safe_webhook_url,
)
from app.models.webhook import Webhook
from app.schemas.notification import mask_webhook_url
from app.services.audit_service import log_audit_event

logger = logging.getLogger("SageAI.webhooks")
router = APIRouter(prefix="/webhooks", tags=["Webhooks"])


@router.post("")
async def create_webhook(
    url: str,
    event: str = "scan.completed",
    current_user: dict = Depends(require_role("admin")),
    db: AsyncSession = Depends(get_db),
):
    """Register a webhook endpoint (admin only)."""
    if event not in ("scan.completed", "scan.failed"):
        raise HTTPException(
            status_code=400, detail="Event must be 'scan.completed' or 'scan.failed'"
        )

    is_safe, error_msg = is_safe_webhook_url(url)
    if not is_safe:
        raise HTTPException(status_code=400, detail=f"Invalid webhook URL: {error_msg}")

    secret = secrets.token_hex(32)
    webhook = Webhook(
        url=url,
        event=event,
        organization_id=current_user["org"],
        secret=secret,
    )
    db.add(webhook)
    await db.commit()
    await db.refresh(webhook)

    await log_audit_event(
        db=db,
        organization_id=current_user["org"],
        user_id=current_user.get("sub"),
        action="WEBHOOK_CREATED",
        resource_type="webhook",
        resource_id=webhook.id,
        details={"event": event, "url": mask_webhook_url(url)},
    )

    return {
        "id": webhook.id,
        "url": mask_webhook_url(url),
        "event": event,
        "secret": secret,
        "message": "Save the secret for HMAC verification.",
    }


@router.get("")
async def list_webhooks(
    current_user: dict = Depends(require_role("admin")),
    db: AsyncSession = Depends(get_db),
):
    """List all webhooks for the organization."""
    result = await db.execute(
        select(Webhook).where(Webhook.organization_id == current_user["org"]).limit(500)
    )
    hooks = result.scalars().all()

    return [
        {
            "id": h.id,
            "url": mask_webhook_url(h.url),
            "event": h.event,
            "is_active": h.is_active,
            "created_at": h.created_at,
        }
        for h in hooks
    ]


@router.delete("/{webhook_id}")
async def delete_webhook(
    webhook_id: str,
    current_user: dict = Depends(require_role("admin")),
    db: AsyncSession = Depends(get_db),
):
    """Delete a webhook."""
    result = await db.execute(
        select(Webhook).where(
            Webhook.id == webhook_id, Webhook.organization_id == current_user["org"]
        )
    )
    hook = result.scalar_one_or_none()
    if not hook:
        raise HTTPException(status_code=404, detail="Webhook not found")

    await db.delete(hook)
    await db.commit()

    await log_audit_event(
        db=db,
        organization_id=current_user["org"],
        user_id=current_user.get("sub"),
        action="WEBHOOK_DELETED",
        resource_type="webhook",
        resource_id=webhook_id,
    )

    return {"message": "Webhook deleted"}


@router.post("/{webhook_id}/test")
async def test_webhook(
    webhook_id: str,
    current_user: dict = Depends(require_role("admin")),
    db: AsyncSession = Depends(get_db),
):
    """Send a signed test payload to a registered webhook endpoint (admin only)."""
    result = await db.execute(
        select(Webhook).where(
            Webhook.id == webhook_id, Webhook.organization_id == current_user["org"]
        )
    )
    hook = result.scalar_one_or_none()
    if not hook:
        raise HTTPException(status_code=404, detail="Webhook not found")

    ok, err = await deliver_single_webhook(
        url=hook.url,
        secret=hook.secret,
        event=hook.event,
        payload={
            "event": hook.event,
            "test": True,
            "webhook_id": hook.id,
            "organization_id": current_user["org"],
            "message": "SageAI test webhook delivery",
        },
        max_attempts=1,
    )

    await log_audit_event(
        db=db,
        organization_id=current_user["org"],
        user_id=current_user.get("sub"),
        action="WEBHOOK_TESTED",
        resource_type="webhook",
        resource_id=webhook_id,
        details={"event": hook.event, "delivered": ok, "error": err or None},
    )

    if not ok:
        raise HTTPException(
            status_code=502,
            detail=f"Webhook test delivery failed: {err}",
        )

    return {
        "status": "delivered",
        "webhook_id": hook.id,
        "event": hook.event,
        "message": "Test webhook payload delivered cleanly.",
    }


async def deliver_single_webhook(
    url: str,
    secret: str,
    event: str,
    payload: dict,
    max_attempts: int = 2,
) -> tuple[bool, str]:
    """Deliver one webhook payload with SSRF guard and short retry backoff."""
    is_safe, error_msg = is_safe_webhook_url(url)
    if not is_safe:
        return False, f"Blocked unsafe URL: {error_msg}"

    body = json.dumps(payload, default=str)
    signature = hmac.new(secret.encode(), body.encode(), hashlib.sha256).hexdigest()
    headers = {
        "Content-Type": "application/json",
        "X-SageAI-Signature": f"sha256={signature}",
        "X-SageAI-Event": event,
    }

    last_error = ""
    async with create_safe_async_client(timeout=10.0, follow_redirects=False) as client:
        for attempt in range(max_attempts):
            try:
                response = await client.post(url, content=body, headers=headers)
                if 200 <= response.status_code < 400:
                    logger.info(f"Webhook delivered: {event} → {url}")
                    return True, ""
                last_error = f"HTTP {response.status_code}"
            except Exception as exc:
                last_error = str(exc)

            if attempt < max_attempts - 1:
                await asyncio.sleep(0.25 * (2**attempt))

    return False, last_error or "Webhook delivery failed"


async def fire_webhook(event: str, org_id: str, payload: dict, db: AsyncSession):
    """Fire all active webhooks for an event in an organization, enqueueing failures to DLQ."""
    from app.services.worker.dlq import enqueue_dead_letter

    result = await db.execute(
        select(Webhook).where(
            Webhook.organization_id == org_id,
            Webhook.event == event,
            Webhook.is_active,
        )
    )
    webhooks = result.scalars().all()

    for hook in webhooks:
        ok, err = await deliver_single_webhook(
            url=hook.url,
            secret=hook.secret,
            event=event,
            payload=payload,
            max_attempts=2,
        )
        if not ok:
            logger.error(f"Webhook failed after retries: {event} → {hook.url}: {err}")
            await enqueue_dead_letter(
                db=db,
                queue_name="webhook_delivery",
                job_type=event,
                organization_id=org_id,
                payload={
                    "webhook_id": hook.id,
                    "url": hook.url,
                    "secret": hook.secret,
                    "event": event,
                    "payload": payload,
                },
                error_message=err,
                attempts=2,
            )
