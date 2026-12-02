"""Dead-Letter Queue (DLQ) persistence, inspection, and replay for failed jobs."""

import json
import logging
from typing import Any, Dict, List, Optional

from sqlalchemy import desc, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.operations import DeadLetterJob
from app.utils.helpers import generate_uuid, utc_now

logger = logging.getLogger("SageAI.dlq")


def _row_to_dict(row: DeadLetterJob) -> Dict[str, Any]:
    return {
        "id": row.id,
        "queue_name": row.queue_name,
        "job_type": row.job_type,
        "organization_id": row.organization_id,
        "payload": json.loads(row.payload_json or "{}"),
        "error_message": row.error_message,
        "attempts": row.attempts,
        "status": row.status,
        "created_at": row.created_at.isoformat() if row.created_at else None,
        "last_attempt_at": row.last_attempt_at.isoformat()
        if row.last_attempt_at
        else None,
        "resolved_at": row.resolved_at.isoformat() if row.resolved_at else None,
    }


async def enqueue_dead_letter(
    db: AsyncSession,
    queue_name: str,
    job_type: str,
    organization_id: str,
    payload: Dict[str, Any],
    error_message: str,
    attempts: int = 1,
) -> DeadLetterJob:
    """Persist a failed async scan or webhook delivery into the Dead-Letter Queue."""
    now = utc_now()
    entry = DeadLetterJob(
        id=generate_uuid(),
        queue_name=queue_name,
        job_type=job_type,
        organization_id=organization_id or "system",
        payload_json=json.dumps(payload, default=str),
        error_message=str(error_message)[:2000],
        attempts=max(int(attempts), 1),
        status="pending",
        created_at=now,
        last_attempt_at=now,
    )
    db.add(entry)
    await db.commit()
    await db.refresh(entry)
    logger.warning(
        "Enqueued DLQ job %s (queue=%s, type=%s, org=%s): %s",
        entry.id,
        queue_name,
        job_type,
        organization_id,
        error_message[:200],
    )
    return entry


async def list_dead_letters(
    db: AsyncSession,
    organization_id: str,
    status: Optional[str] = None,
    limit: int = 50,
) -> List[Dict[str, Any]]:
    """List tenant-scoped DLQ entries sorted newest first."""
    query = select(DeadLetterJob).where(
        DeadLetterJob.organization_id == organization_id
    )
    if status:
        query = query.where(DeadLetterJob.status == status.lower())
    query = query.order_by(desc(DeadLetterJob.created_at)).limit(limit)
    res = await db.execute(query)
    return [_row_to_dict(row) for row in res.scalars().all()]


async def replay_dead_letter(
    db: AsyncSession, dlq_id: str, organization_id: str
) -> Optional[Dict[str, Any]]:
    """Replay a tenant-owned pending/failed DLQ job cleanly."""
    res = await db.execute(
        select(DeadLetterJob).where(
            DeadLetterJob.id == dlq_id,
            DeadLetterJob.organization_id == organization_id,
        )
    )
    job = res.scalar_one_or_none()
    if not job:
        return None
    if job.status == "replayed":
        return _row_to_dict(job)

    payload = json.loads(job.payload_json or "{}")
    job.attempts += 1
    job.last_attempt_at = utc_now()

    if (
        job.queue_name == "scan_worker"
        and payload.get("scan_id")
        and payload.get("target")
    ):
        from app.services.worker.fleet_manager import fleet_manager

        await fleet_manager.dispatch_scan(
            db=db,
            scan_id=payload["scan_id"],
            target=payload["target"],
            org_id=organization_id,
            scan_type=payload.get("scan_type", "full"),
        )
    elif job.queue_name == "webhook_delivery":
        from app.routers.webhook_routes import deliver_single_webhook

        url = payload.get("url")
        secret = payload.get("secret", "")
        event = payload.get("event", "scan.completed")
        body_payload = payload.get("payload", {})
        if url:
            ok, err = await deliver_single_webhook(
                url=url, secret=secret, event=event, payload=body_payload
            )
            if not ok:
                job.error_message = err or "Replay delivery failed"
                job.status = "pending"
                await db.commit()
                return _row_to_dict(job)

    job.status = "replayed"
    job.resolved_at = utc_now()
    await db.commit()
    await db.refresh(job)
    return _row_to_dict(job)
