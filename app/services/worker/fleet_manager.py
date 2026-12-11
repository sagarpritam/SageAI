"""Distributed Ephemeral Scanner Worker Fleet Manager.

Decouples network scans from the web API server, handles Celery job dispatch,
enforces idempotency keys, manages scan retry limits, and provides resilient
fallback when Redis brokers are unavailable.
"""

import asyncio
import hashlib
import logging
import os
import socket
import time
import urllib.parse
from datetime import datetime, timedelta, timezone
from typing import Any, Dict, Optional, cast

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

import app.core.database as database_module
from app.core.config import settings
from app.core.observability import (
    record_scan_observation,
    record_scan_queue_delay,
    record_scan_retry,
)
from app.models.scan import Scan
from app.schemas.scan import ScanJobContract
from app.services.alerting.dispatcher import dispatch_security_alert
from app.services.asset_inventory.verification_service import (
    ScanAuthorizationError,
    verify_worker_scan_scope,
)
from app.services.audit_service import log_audit_event
from app.services.finding_lifecycle_service import persist_findings_with_lifecycle
from app.services.risk_engine import calculate_risk
from app.services.worker.dlq import enqueue_dead_letter

logger = logging.getLogger("SageAI.fleet")


def is_broker_online(timeout: float = 0.2) -> bool:
    """Fast socket probe to determine whether the Celery Redis broker is responsive."""
    try:
        raw_url = os.getenv("REDIS_URL")
        if raw_url is not None and not raw_url.strip():
            return False
        redis_url = (raw_url or "redis://localhost:6379/0").strip()
        if not redis_url.startswith(("redis://", "rediss://")):
            return False
        parsed = urllib.parse.urlparse(redis_url)
        host = parsed.hostname or "localhost"
        port = parsed.port or 6379
        with socket.create_connection((host, port), timeout=timeout):
            return True
    except OSError:
        return False


def generate_scan_idempotency_key(
    org_id: str, target: str, scan_type: str = "full"
) -> str:
    """Generate deterministic idempotency hash based on tenant, target, and 5-minute time window."""
    window = datetime.now(timezone.utc).strftime("%Y%m%d%H%M")[:11]  # 5-minute block
    raw = f"{org_id}:{target.lower().strip()}:{scan_type}:{window}"
    return hashlib.sha256(raw.encode()).hexdigest()[:24]


class FleetManager:
    """Orchestrates distributed worker task queues, idempotency, and durable scan execution."""

    def __init__(self):
        self._max_retries = 3
        self._local_tasks: Dict[str, asyncio.Task[Any]] = {}

    def _spawn_local_worker(
        self,
        scan_id: str,
        target: str,
        org_id: str,
        deep_scan: bool,
        allow_active_probes: bool = False,
    ) -> None:
        task = asyncio.create_task(
            self._execute_scan_worker(
                scan_id,
                target,
                org_id,
                deep_scan,
                allow_active_probes=allow_active_probes,
            )
        )
        self._local_tasks[scan_id] = task

        def _cleanup(_task: asyncio.Task[Any]) -> None:
            self._local_tasks.pop(scan_id, None)

        task.add_done_callback(_cleanup)

    async def check_idempotency(
        self,
        db: AsyncSession,
        org_id: str,
        idempotency_key: str,
        current_scan_id: Optional[str] = None,
    ) -> Optional[Scan]:
        """Check if an identical scan was already submitted recently for this organization."""
        if not idempotency_key:
            return None

        cutoff = datetime.now(timezone.utc) - timedelta(minutes=10)
        query = select(Scan).where(
            Scan.organization_id == org_id,
            Scan.idempotency_key == idempotency_key,
            Scan.created_at >= cutoff,
        )
        if current_scan_id:
            query = query.where(Scan.id != current_scan_id)

        res = await db.execute(query.order_by(Scan.created_at.desc()))
        return res.scalar_one_or_none()

    async def dispatch_scan(
        self,
        db: AsyncSession,
        scan_id: str,
        target: str,
        org_id: str,
        scan_type: str = "full",
        idempotency_key: Optional[str] = None,
        deep_scan: bool = False,
        allow_active_probes: bool = False,
    ) -> Dict[str, Any]:
        """
        Dispatch a scan to the distributed Celery worker fleet.
        Falls back to resilient async background execution if broker is offline.
        """
        job = ScanJobContract(
            scan_id=scan_id,
            organization_id=org_id,
            target=target,
            scan_type=scan_type,
            deep_scan=deep_scan,
            allow_active_probes=allow_active_probes,
            idempotency_key=idempotency_key,
        )
        # Fetch and initialize scan state strictly scoped to org_id
        res = await db.execute(
            select(Scan).where(
                Scan.id == job.scan_id, Scan.organization_id == job.organization_id
            )
        )
        scan = res.scalar_one_or_none()
        if not scan:
            raise ValueError(f"Scan '{scan_id}' not found")

        idem_key = job.idempotency_key or generate_scan_idempotency_key(
            job.organization_id, job.target, job.scan_type
        )
        scan.idempotency_key = idem_key
        scan.scan_type = job.scan_type
        scan.status = "queued"
        scan.stage = "queued"
        scan.progress = 5
        await db.commit()

        # Attempt Celery task dispatch
        celery_task_id = None
        dispatched_via = "celery"

        if is_broker_online():
            try:
                from app.tasks import run_scan_task

                # Attempt Celery dispatch
                task = cast(Any, run_scan_task).apply_async(
                    args=[job.scan_id, job.target, job.organization_id],
                    kwargs={
                        "deep_scan": job.deep_scan,
                        "scan_type": job.scan_type,
                        "allow_active_probes": job.allow_active_probes,
                        "idempotency_key": idem_key,
                    },
                    countdown=0,
                    retry=False,
                )
                celery_task_id = task.id
                scan.celery_task_id = celery_task_id
                await db.commit()
                logger.info(
                    f"Dispatched scan {scan_id} to Celery worker (Task ID: {celery_task_id})"
                )
            except Exception as e:
                logger.warning(
                    f"Celery broker unavailable ({e}); falling back to in-process worker fleet runner."
                )
                dispatched_via = "local_fleet_async"
                self._spawn_local_worker(
                    job.scan_id,
                    job.target,
                    job.organization_id,
                    job.deep_scan,
                    allow_active_probes=job.allow_active_probes,
                )
        else:
            logger.info(
                "Redis broker offline; using resilient in-process worker fleet runner."
            )
            dispatched_via = "local_fleet_async"
            self._spawn_local_worker(
                job.scan_id,
                job.target,
                job.organization_id,
                job.deep_scan,
                allow_active_probes=job.allow_active_probes,
            )

        return {
            "scan_id": scan.id,
            "target": target,
            "status": "queued",
            "stage": "queued",
            "progress": 5,
            "idempotency_key": idem_key,
            "celery_task_id": celery_task_id,
            "execution_mode": dispatched_via,
        }

    async def _execute_scan_worker(
        self,
        scan_id: str,
        target: str,
        org_id: str,
        deep_scan: bool = False,
        session: Optional[AsyncSession] = None,
        allow_active_probes: bool = False,
    ) -> None:
        """Durable scan executor with staged progress tracking and alert notification hooks."""
        if session is not None:
            await self._run_worker_with_session(
                session,
                scan_id,
                target,
                org_id,
                deep_scan,
                allow_active_probes=allow_active_probes,
            )
        else:
            async with database_module.AsyncSessionLocal() as db:
                await self._run_worker_with_session(
                    db,
                    scan_id,
                    target,
                    org_id,
                    deep_scan,
                    allow_active_probes=allow_active_probes,
                )

    async def _run_worker_with_session(
        self,
        db: AsyncSession,
        scan_id: str,
        target: str,
        org_id: str,
        deep_scan: bool = False,
        allow_active_probes: bool = False,
    ) -> None:
        """Internal execution body for worker scan."""
        from app.services.scanner_service import run_all_scans

        job = ScanJobContract(
            scan_id=scan_id,
            organization_id=org_id,
            target=target,
            deep_scan=deep_scan,
            allow_active_probes=allow_active_probes,
        )
        try:
            scan, effective_active_probes = await verify_worker_scan_scope(db, job)
        except ScanAuthorizationError as auth_err:
            logger.warning(
                "Worker scan %s rejected by scope/tenant guard: %s",
                scan_id,
                auth_err,
            )
            return

        if scan.status == "cancelled":
            logger.info("Worker scan %s already cancelled prior to start.", scan_id)
            return

        record_scan_queue_delay(getattr(scan, "created_at", None))
        worker_t0 = time.perf_counter()
        try:
            # Stage 1: Transition to running
            scan.status = "running"
            scan.stage = "reconnaissance"
            scan.progress = 20
            await db.commit()

            # Stage 2: Deep network execution
            scan.stage = "network_scanning"
            scan.progress = 50
            await db.commit()

            raw_findings = await run_all_scans(
                scan.target,
                scan_id=scan.id,
                allow_active_probes=effective_active_probes,
            )

            # Stage 3: Risk evaluation & finding persistence
            scan.stage = "risk_analysis"
            scan.progress = 80
            await db.commit()

            from app.agents.analyzer import analyze_findings

            findings_data = analyze_findings(raw_findings)
            risk = calculate_risk(findings_data)

            scan.set_findings(findings_data)
            scan.risk_score = risk.get("risk_score", 0)
            scan.risk_level = risk.get("risk_level", "Low")
            scan.status = "completed"
            scan.stage = "completed"
            scan.progress = 100

            # Replace any prior findings idempotently on retry with lifecycle continuity
            await persist_findings_with_lifecycle(
                db,
                scan_id=scan.id,
                organization_id=org_id,
                target=scan.target,
                findings_data=findings_data,
            )

            await db.commit()
            record_scan_observation(
                "completed", "worker", time.perf_counter() - worker_t0
            )
            logger.info(
                f"Worker fleet completed scan {scan_id} with {len(findings_data)} findings."
            )

            # Dispatch notification alerts (Phase 01 integration)
            await dispatch_security_alert(
                db=db,
                organization_id=org_id,
                title=f"Scan Completed: {target} ({scan.risk_level} Risk)",
                target=target,
                severity=scan.risk_level.lower() if scan.risk_level else "medium",
                risk_score=float(scan.risk_score or 0.0),
                details=f"Scan completed with {len(findings_data)} findings identified.",
                findings_count=len(findings_data),
                metadata={"scan_id": scan.id, "risk_score": scan.risk_score},
            )

            # Record tamper-evident audit trail (Phase 00 integration)
            await log_audit_event(
                db=db,
                organization_id=org_id,
                action="SCAN_COMPLETED",
                resource_type="scan",
                resource_id=scan.id,
                details={
                    "target": target,
                    "risk_score": scan.risk_score,
                    "total_findings": len(findings_data),
                },
            )

        except asyncio.CancelledError:
            logger.info("Worker scan %s cancelled cleanly.", scan_id)
            try:
                await db.rollback()
                refreshed = (
                    await db.execute(select(Scan).where(Scan.id == scan_id))
                ).scalar_one_or_none()
                if refreshed and refreshed.status not in ("completed", "failed"):
                    refreshed.status = "cancelled"
                    refreshed.stage = "cancelled"
                    await db.commit()
            except Exception as cancel_err:
                logger.warning(
                    "Failed persisting cancellation for %s: %s", scan_id, cancel_err
                )
            return
        except Exception as e:
            logger.error(
                f"Worker scan {scan_id} encountered fatal error: {e}", exc_info=True
            )
            record_scan_observation("failed", "worker", time.perf_counter() - worker_t0)
            record_scan_retry("worker")
            await db.rollback()
            failed_scan = (
                await db.execute(select(Scan).where(Scan.id == scan_id))
            ).scalar_one_or_none()
            if failed_scan is None:
                return
            failed_scan.status = "failed"
            failed_scan.stage = "error"
            failed_scan.retry_count += 1
            await db.commit()

            try:
                await enqueue_dead_letter(
                    db=db,
                    queue_name="scan_worker",
                    job_type="run_scan",
                    organization_id=org_id,
                    payload={
                        "scan_id": failed_scan.id,
                        "target": target,
                        "scan_type": failed_scan.scan_type,
                    },
                    error_message=str(e),
                    attempts=failed_scan.retry_count,
                )
            except Exception as dlq_err:
                logger.warning(
                    "Failed to write scan %s to DLQ: %s", failed_scan.id, dlq_err
                )

            await log_audit_event(
                db=db,
                organization_id=org_id,
                action="SCAN_FAILED",
                resource_type="scan",
                resource_id=failed_scan.id,
                details={"target": target, "error": str(e)},
            )

    async def drain_local_tasks(self, timeout: float = 2.0) -> int:
        """Cancel and await active in-process worker tasks on shutdown."""
        pending = [t for t in list(self._local_tasks.values()) if not t.done()]
        for task in pending:
            task.cancel()
        if pending:
            await asyncio.wait(pending, timeout=timeout)
        self._local_tasks.clear()
        return len(pending)

    async def cancel_scan(
        self, db: AsyncSession, scan_id: str, org_id: str
    ) -> Dict[str, Any]:
        """Cancel/terminate an active scan job in the worker fleet."""
        res = await db.execute(
            select(Scan).where(Scan.id == scan_id, Scan.organization_id == org_id)
        )
        scan = res.scalar_one_or_none()
        if not scan:
            return {
                "error": f"Scan '{scan_id}' not found or unauthorized",
                "authorized": False,
            }

        if scan.status in ("completed", "failed", "cancelled"):
            return {
                "authorized": True,
                "scan_id": scan.id,
                "status": scan.status,
                "message": f"Scan is already in final state: {scan.status}",
            }

        # Cancel in-process worker task if running locally
        local_task = self._local_tasks.pop(scan_id, None)
        if local_task and not local_task.done():
            local_task.cancel()

        # Revoke Celery task if ID exists
        if scan.celery_task_id:
            try:
                from app.tasks import celery_app

                celery_app.control.revoke(
                    scan.celery_task_id, terminate=True, signal="SIGTERM"
                )
                logger.info(
                    f"Revoked Celery task {scan.celery_task_id} for scan {scan_id}"
                )
            except Exception as e:
                logger.warning(
                    f"Could not revoke Celery task {scan.celery_task_id}: {e}"
                )

        scan.status = "cancelled"
        scan.stage = "cancelled"
        await db.commit()

        await log_audit_event(
            db=db,
            organization_id=org_id,
            action="SCAN_CANCELLED",
            resource_type="scan",
            resource_id=scan.id,
            details={"target": scan.target},
        )

        return {
            "authorized": True,
            "scan_id": scan.id,
            "status": "cancelled",
            "message": "Scan cancelled successfully.",
        }

    async def get_fleet_status(self, db: AsyncSession) -> Dict[str, Any]:
        """Inspect queue length, active workers, and Redis broker connectivity."""
        broker_connected = False
        active_workers = 0

        try:
            if is_broker_online():
                from app.tasks import celery_app

                conn = celery_app.connection()
                conn.ensure_connection(max_retries=1)
                broker_connected = True

                inspect = celery_app.control.inspect(timeout=0.5)
                if inspect:
                    active = inspect.active()
                    if active:
                        active_workers = len(active)
        except Exception:
            broker_connected = False

        # Query database scan metrics
        status_counts_res = await db.execute(
            select(Scan.status, func.count(Scan.id)).group_by(Scan.status)
        )
        counts = {str(row[0]): int(row[1]) for row in status_counts_res.all()}

        # Determine honest fleet health rather than trivial running>=0
        pending_dlq = counts.get("failed", 0)
        is_degraded = (
            (settings.is_production and not broker_connected)
            or counts.get("queued", 0) >= 50
            or pending_dlq >= 50
        )

        return {
            "status": "degraded" if is_degraded else "healthy",
            "execution_mode": "celery_broker"
            if broker_connected
            else "local_async_fallback",
            "broker_connected": broker_connected,
            "active_workers": active_workers,
            "scans": {
                "queued": counts.get("queued", 0),
                "running": counts.get("running", 0),
                "completed": counts.get("completed", 0),
                "failed": counts.get("failed", 0),
                "cancelled": counts.get("cancelled", 0),
            },
            "timestamp": datetime.now(timezone.utc).isoformat(),
        }


fleet_manager = FleetManager()
