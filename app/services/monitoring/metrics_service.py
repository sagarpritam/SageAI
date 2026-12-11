"""Phase 05 Operations & Reliability Metrics Service.

Collects operational signals:
- Worker fleet queue backlog & concurrency
- Alert delivery latency & SLA compliance (P50, P95, P99)
- Threat intelligence feed freshness (stale feed detection)
- Remediation approval velocity & failure rates
- Distributed trace correlation rates
"""

import time
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import settings
from app.core.observability import get_scan_telemetry_snapshot
from app.models.notification import NotificationChannel
from app.models.operations import DeadLetterJob, OrgLLMUsage
from app.models.remediation_patch import RemediationPatch
from app.models.scan import Scan
from app.services.worker.fleet_manager import fleet_manager

# Recorded alert dispatch timings in-memory (ms); empty until real alerts fire
_ALERT_LATENCY_SAMPLES: List[float] = []
_LAST_FEED_SYNC_TIME: float = time.time() - 3600  # Initialized at boot until feed sync

SLO_TARGETS: Dict[str, Dict[str, Any]] = {
    "scan_queue_delay_p95_ms": {
        "name": "Scan Queue Delay P95",
        "operator": "<=",
        "target": 5000.0,
        "unit": "ms",
    },
    "scan_completion_rate": {
        "name": "Scan Completion Rate",
        "operator": ">=",
        "target": 0.95,
        "unit": "ratio",
    },
    "alert_dispatch_p95_ms": {
        "name": "Alert Dispatch P95 Latency",
        "operator": "<=",
        "target": 1000.0,
        "unit": "ms",
    },
    "threat_feed_freshness_hours": {
        "name": "Threat Feed Max Staleness",
        "operator": "<=",
        "target": 24.0,
        "unit": "hours",
    },
    "worker_dlq_pending": {
        "name": "Pending Dead-Letter Jobs",
        "operator": "==",
        "target": 0,
        "unit": "jobs",
    },
    "production_broker_availability": {
        "name": "Production Worker Broker Availability",
        "operator": "==",
        "target": True,
        "unit": "boolean",
    },
}


def evaluate_slos(
    *,
    queue_delay_ms: Dict[str, Any],
    finished_scans: int,
    error_rate: float,
    alert_p95_ms: float,
    alert_sample_count: int,
    hours_since_sync: float,
    pending_dlq: int,
    broker_connected: bool,
    is_production: bool,
) -> Dict[str, Any]:
    """Evaluate SLO compliance strictly from collected operational telemetry."""
    q_samples = int(queue_delay_ms.get("sample_count", 0) or 0)
    q_p95 = float(queue_delay_ms.get("p95", 0.0) or 0.0)
    completion_rate = round(1.0 - error_rate, 4) if finished_scans > 0 else None

    objectives: List[Dict[str, Any]] = [
        {
            "id": "scan_queue_delay_p95_ms",
            **SLO_TARGETS["scan_queue_delay_p95_ms"],
            "observed": q_p95 if q_samples > 0 else None,
            "sample_count": q_samples,
            "measured": q_samples > 0,
            "status": (
                "insufficient_data"
                if q_samples == 0
                else ("met" if q_p95 <= 5000.0 else "breached")
            ),
        },
        {
            "id": "scan_completion_rate",
            **SLO_TARGETS["scan_completion_rate"],
            "observed": completion_rate,
            "sample_count": finished_scans,
            "measured": finished_scans > 0,
            "status": (
                "insufficient_data"
                if finished_scans == 0
                else ("met" if (completion_rate or 0.0) >= 0.95 else "breached")
            ),
        },
        {
            "id": "alert_dispatch_p95_ms",
            **SLO_TARGETS["alert_dispatch_p95_ms"],
            "observed": alert_p95_ms if alert_sample_count > 0 else None,
            "sample_count": alert_sample_count,
            "measured": alert_sample_count > 0,
            "status": (
                "insufficient_data"
                if alert_sample_count == 0
                else ("met" if alert_p95_ms <= 1000.0 else "breached")
            ),
        },
        {
            "id": "threat_feed_freshness_hours",
            **SLO_TARGETS["threat_feed_freshness_hours"],
            "observed": round(hours_since_sync, 2),
            "sample_count": 1,
            "measured": True,
            "status": "met" if hours_since_sync <= 24.0 else "breached",
        },
        {
            "id": "worker_dlq_pending",
            **SLO_TARGETS["worker_dlq_pending"],
            "observed": pending_dlq,
            "sample_count": 1,
            "measured": True,
            "status": "met" if pending_dlq == 0 else "breached",
        },
        {
            "id": "production_broker_availability",
            **SLO_TARGETS["production_broker_availability"],
            "observed": broker_connected,
            "sample_count": 1,
            "measured": is_production,
            "status": (
                "not_applicable"
                if not is_production
                else ("met" if broker_connected else "breached")
            ),
        },
    ]

    met_count = sum(1 for o in objectives if o["status"] == "met")
    breached_count = sum(1 for o in objectives if o["status"] == "breached")
    insufficient_count = sum(
        1 for o in objectives if o["status"] == "insufficient_data"
    )
    return {
        "targets": SLO_TARGETS,
        "objectives": objectives,
        "summary": {
            "met": met_count,
            "breached": breached_count,
            "insufficient_data": insufficient_count,
            "overall_slo_compliant": breached_count == 0,
        },
    }


def record_alert_dispatch_timing(latency_ms: float) -> None:
    """Record an alert dispatch latency sample."""
    _ALERT_LATENCY_SAMPLES.append(latency_ms)
    if len(_ALERT_LATENCY_SAMPLES) > 1000:
        _ALERT_LATENCY_SAMPLES.pop(0)


def record_feed_sync_timestamp(ts: Optional[float] = None) -> None:
    """Update threat intelligence feed synchronization timestamp."""
    global _LAST_FEED_SYNC_TIME
    _LAST_FEED_SYNC_TIME = ts if ts is not None else time.time()


def compute_percentiles(samples: List[float]) -> Dict[str, float]:
    """Compute P50, P95, and P99 percentiles."""
    if not samples:
        return {"p50": 0.0, "p95": 0.0, "p99": 0.0}
    sorted_s = sorted(samples)
    n = len(sorted_s)
    p50_idx = int(0.50 * n)
    p95_idx = min(int(0.95 * n), n - 1)
    p99_idx = min(int(0.99 * n), n - 1)
    return {
        "p50": round(sorted_s[p50_idx], 2),
        "p95": round(sorted_s[p95_idx], 2),
        "p99": round(sorted_s[p99_idx], 2),
    }


async def get_operational_metrics(db: AsyncSession) -> Dict[str, Any]:
    """Compile comprehensive operations & reliability scorecard."""
    now_ts = time.time()

    # 1. Scan Queue & Worker Fleet Depth
    queue_counts = {
        "queued": 0,
        "running": 0,
        "completed": 0,
        "failed": 0,
        "cancelled": 0,
    }
    res = await db.execute(
        select(Scan.status, func.count(Scan.id)).group_by(Scan.status)
    )
    for st, count in res.all():
        if st in queue_counts:
            queue_counts[st] = count

    fleet_stat = await fleet_manager.get_fleet_status(db)
    dlq_res = await db.execute(
        select(func.count(DeadLetterJob.id)).where(DeadLetterJob.status == "pending")
    )
    pending_dlq = int(dlq_res.scalar() or 0)

    retry_res = await db.execute(select(func.coalesce(func.sum(Scan.retry_count), 0)))
    db_retries = int(retry_res.scalar() or 0)
    cost_res = await db.execute(
        select(func.coalesce(func.sum(OrgLLMUsage.total_cost_usd), 0.0))
    )
    db_cost_usd = float(cost_res.scalar() or 0.0)

    telemetry = get_scan_telemetry_snapshot()
    finished_scans = queue_counts["completed"] + queue_counts["failed"]
    error_rate = (
        round(queue_counts["failed"] / finished_scans, 4) if finished_scans > 0 else 0.0
    )
    total_cost_usd = max(db_cost_usd, float(telemetry["observed_llm_cost_usd"]))
    cost_per_scan_usd = (
        round(total_cost_usd / max(finished_scans, 1), 6) if total_cost_usd > 0 else 0.0
    )
    total_retries = max(db_retries, int(telemetry["runtime_retries"]))

    # 2. Alert SLA & Latency Distribution
    alert_percentiles = compute_percentiles(_ALERT_LATENCY_SAMPLES)
    channels_res = await db.execute(
        select(
            NotificationChannel.channel_type, func.count(NotificationChannel.id)
        ).group_by(NotificationChannel.channel_type)
    )
    active_channels: Dict[str, int] = {
        str(ch): int(cnt) for ch, cnt in channels_res.all()
    }

    # 3. Threat Feed Freshness & Stale Detection
    hours_since_sync = (now_ts - _LAST_FEED_SYNC_TIME) / 3600.0
    is_feed_stale = hours_since_sync > 24.0  # Stale if not updated within 24 hours

    # 4. Remediation Velocity (SagePatch)
    patch_counts = {"proposed": 0, "approved": 0, "rejected": 0, "applied": 0}
    patch_res = await db.execute(
        select(RemediationPatch.status, func.count(RemediationPatch.id)).group_by(
            RemediationPatch.status
        )
    )
    for p_st, count in patch_res.all():
        st_name = p_st.value if hasattr(p_st, "value") else str(p_st)
        if st_name in patch_counts:
            patch_counts[st_name] = count

    active_alerts: List[Dict[str, Any]] = []
    if pending_dlq > 0:
        active_alerts.append(
            {
                "id": "dlq_pending_alert",
                "severity": "critical" if pending_dlq >= 10 else "warning",
                "message": f"{pending_dlq} failed job(s) awaiting DLQ replay.",
            }
        )
    if finished_scans >= 4 and error_rate > 0.25:
        active_alerts.append(
            {
                "id": "scan_error_rate_high",
                "severity": "critical" if error_rate > 0.5 else "warning",
                "message": f"Scan failure rate elevated at {error_rate * 100:.1f}%.",
            }
        )
    if queue_counts["queued"] >= 25:
        active_alerts.append(
            {
                "id": "queue_backlog_high",
                "severity": "warning",
                "message": f"{queue_counts['queued']} scans queued in backlog.",
            }
        )
    if is_feed_stale:
        active_alerts.append(
            {
                "id": "threat_feed_stale",
                "severity": "warning",
                "message": "Threat intelligence feed has not synced in >24 hours.",
            }
        )
    if settings.is_production and not fleet_stat.get("broker_connected", False):
        active_alerts.append(
            {
                "id": "broker_offline_in_production",
                "severity": "critical",
                "message": "Redis/Celery broker unreachable in production environment.",
            }
        )

    overall_status = "healthy"
    if any(a["severity"] == "critical" for a in active_alerts):
        overall_status = "critical"
    elif active_alerts:
        overall_status = "warning"

    return {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "overall_status": overall_status,
        "scan_fleet": {
            "backlog_depth": queue_counts["queued"],
            "running_scans": queue_counts["running"],
            "completed_scans": queue_counts["completed"],
            "failed_scans": queue_counts["failed"],
            "cancelled_scans": queue_counts["cancelled"],
            "error_rate": error_rate,
            "total_retries": total_retries,
            "queue_delay_ms": telemetry["queue_delay_ms"],
            "duration_ms": telemetry["duration_ms"],
            "osint_source_coverage": telemetry["osint_source_coverage"],
            "cost_per_scan_usd": cost_per_scan_usd,
            "total_llm_cost_usd": round(total_cost_usd, 6),
            "broker_connected": fleet_stat.get("broker_connected", False),
            "execution_mode": fleet_stat.get("execution_mode", "local_async_fallback"),
            "worker_concurrency_capacity": fleet_stat.get("active_workers", 0) or 4,
            "fleet_status": fleet_stat.get("status", "healthy"),
            "dlq_pending_count": pending_dlq,
        },
        "alert_operations": {
            "sample_count": len(_ALERT_LATENCY_SAMPLES),
            "p50_latency_ms": alert_percentiles["p50"],
            "p95_latency_ms": alert_percentiles["p95"],
            "p99_latency_ms": alert_percentiles["p99"],
            "sla_compliant": (
                alert_percentiles["p95"] < 1000.0 if _ALERT_LATENCY_SAMPLES else None
            ),
            "active_channels_count": sum(active_channels.values()),
            "channels_breakdown": active_channels,
        },
        "threat_feed_intel": {
            "last_sync_timestamp": datetime.fromtimestamp(
                _LAST_FEED_SYNC_TIME, timezone.utc
            ).isoformat(),
            "hours_since_sync": round(hours_since_sync, 2),
            "is_stale": is_feed_stale,
            "status": "warning_stale" if is_feed_stale else "healthy",
        },
        "remediation_velocity": {
            "pending_approval": patch_counts["proposed"],
            "dispatched_prs": patch_counts["approved"],
            "rejected_patches": patch_counts["rejected"],
            "approval_ratio": (
                round(
                    patch_counts["approved"]
                    / (patch_counts["approved"] + patch_counts["rejected"]),
                    2,
                )
                if (patch_counts["approved"] + patch_counts["rejected"]) > 0
                else 1.0
            ),
        },
        "alerts": {
            "active_count": len(active_alerts),
            "active": active_alerts,
        },
        "slos": evaluate_slos(
            queue_delay_ms=telemetry["queue_delay_ms"],
            finished_scans=finished_scans,
            error_rate=error_rate,
            alert_p95_ms=alert_percentiles["p95"],
            alert_sample_count=len(_ALERT_LATENCY_SAMPLES),
            hours_since_sync=hours_since_sync,
            pending_dlq=pending_dlq,
            broker_connected=fleet_stat.get("broker_connected", False),
            is_production=settings.is_production,
        ),
    }
