"""Phase 05 Telemetry, Operations Metrics, and DAST API Routes.

Exposes:
- GET /telemetry/traces: Recent trace waterfall overviews
- GET /telemetry/traces/{trace_id}: Full span tree for a distributed trace
- GET /metrics/operations: Real-time operational reliability & SLA metrics
- POST /dast/scan: Two-tier DAST scanner (passive baseline + authorized staging active)
"""

from datetime import datetime, timezone
from typing import Optional

from fastapi import APIRouter, Depends, HTTPException, Query, status
from pydantic import BaseModel, Field
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.security import get_current_user, require_role, resolve_org_id
from app.core.telemetry import build_otlp_traces_payload, trace_storage
from app.models.organization import Organization
from app.models.scan import Scan
from app.services.ai_resilience import token_tracker
from app.services.dast.zap_scanner import DASTAuthorizationError, StagedDASTScanner
from app.services.monitoring.metrics_service import get_operational_metrics
from app.services.subscription import get_plan
from app.services.worker.dlq import list_dead_letters, replay_dead_letter

router = APIRouter(tags=["Observability & Release Hardening"])


class DASTScanRequest(BaseModel):
    target: str = Field(
        ..., description="Target URL (e.g. https://staging.example.com)"
    )
    mode: str = Field(
        default="passive",
        description="'passive' (baseline) or 'active' (staging probes)",
    )
    is_authorized: bool = Field(
        default=False, description="Whether target is an authorized staging asset"
    )


# ─────────────────────────────────────────────────────────────
# 1. Distributed Traces Endpoints
# ─────────────────────────────────────────────────────────────


@router.get("/telemetry/traces")
async def list_recent_traces(
    limit: int = Query(default=30, ge=1, le=100),
    current_user: dict = Depends(get_current_user),
):
    """Retrieve recent distributed trace waterfalls with span counts and timing."""
    traces = trace_storage.get_recent_traces(limit=limit)
    return {
        "count": len(traces),
        "traces": traces,
    }


@router.get("/telemetry/traces/{trace_id}")
async def get_trace_waterfall(
    trace_id: str,
    current_user: dict = Depends(get_current_user),
):
    """Retrieve all chronological spans for a specific trace ID."""
    spans = trace_storage.get_trace(trace_id)
    if not spans:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Trace '{trace_id}' not found in telemetry storage.",
        )

    total_duration = sum(s["duration_ms"] for s in spans)
    return {
        "trace_id": trace_id,
        "span_count": len(spans),
        "total_duration_ms": round(total_duration, 2),
        "spans": spans,
    }


# ─────────────────────────────────────────────────────────────
# 2. Operations & Reliability Metrics Endpoint
# ─────────────────────────────────────────────────────────────


@router.get("/metrics/operations")
async def operational_scorecard(
    db: AsyncSession = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """Real-time operational reliability metrics (Queue backlog, Alert SLA, Threat feed freshness)."""
    return await get_operational_metrics(db)


@router.get("/telemetry/otel")
async def export_otlp_traces(
    limit: int = Query(default=30, ge=1, le=100),
    current_user: dict = Depends(get_current_user),
):
    """Export recent spans in OpenTelemetry OTLP/HTTP JSON format."""
    return build_otlp_traces_payload(limit=limit)


@router.get("/metrics/finops")
async def get_finops_quota_metrics(
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Return tenant-scoped LLM token/USD spend and monthly scan quota utilization."""
    org_id = resolve_org_id(current_user)
    llm_usage = await token_tracker.async_get_usage(db, org_id)

    org = await db.get(Organization, org_id)
    plan_name = org.plan if org else "starter"
    plan_limits = get_plan(plan_name)
    month_start = datetime.now(timezone.utc).replace(
        day=1, hour=0, minute=0, second=0, microsecond=0
    )
    scan_res = await db.execute(
        select(func.count(Scan.id)).where(
            Scan.organization_id == org_id,
            Scan.created_at >= month_start,
        )
    )
    monthly_scans = int(scan_res.scalar() or 0)
    max_scans = int(plan_limits.get("max_scans_per_month", 20))

    return {
        "organization_id": org_id,
        "plan": plan_name,
        "llm_quota": llm_usage,
        "scan_quota": {
            "scans_this_month": monthly_scans,
            "max_scans_per_month": max_scans,
            "remaining_scans": -1
            if max_scans == -1
            else max(max_scans - monthly_scans, 0),
        },
    }


@router.get("/ops/dlq")
async def get_org_dlq_jobs(
    status_filter: Optional[str] = Query(default=None, alias="status"),
    limit: int = Query(default=50, ge=1, le=200),
    current_user: dict = Depends(require_role("admin")),
    db: AsyncSession = Depends(get_db),
):
    """List Dead-Letter Queue jobs scoped strictly to the caller's organization (admin only)."""
    org_id = resolve_org_id(current_user)
    jobs = await list_dead_letters(
        db=db, organization_id=org_id, status=status_filter, limit=limit
    )
    return {"count": len(jobs), "jobs": jobs}


@router.post("/ops/dlq/{job_id}/replay")
async def replay_org_dlq_job(
    job_id: str,
    current_user: dict = Depends(require_role("admin")),
    db: AsyncSession = Depends(get_db),
):
    """Replay a failed scan or webhook job from the Dead-Letter Queue (admin only)."""
    org_id = resolve_org_id(current_user)
    replayed = await replay_dead_letter(db=db, dlq_id=job_id, organization_id=org_id)
    if replayed is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="DLQ job not found or unauthorized.",
        )
    return {"status": "success", "job": replayed}


# ─────────────────────────────────────────────────────────────
# 3. Authorized Staging DAST Scanner Endpoint
# ─────────────────────────────────────────────────────────────


@router.post("/dast/scan")
async def run_dast_scan(
    payload: DASTScanRequest,
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Run staged DAST verification.

    - Mode 'passive': Safe baseline response header, cookie, and disclosure analysis.
    - Mode 'active': Controlled probing restricted strictly to DB-verified staging assets.
    """
    from app.core.ssrf import validate_public_url
    from app.services.asset_inventory.verification_service import is_target_authorized

    is_safe, ssrf_reason = validate_public_url(payload.target)
    if not is_safe:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Target URL is not permitted for DAST scanning: {ssrf_reason}",
        )

    mode = payload.mode.lower()
    org_id = resolve_org_id(current_user)
    db_verified = await is_target_authorized(db, org_id, payload.target)
    is_authorized_staging = bool(payload.is_authorized and db_verified)

    scanner = StagedDASTScanner()
    try:
        results = await scanner.scan_target(
            target_url=payload.target,
            is_authorized_staging=is_authorized_staging,
            mode=mode,
        )
        return results
    except DASTAuthorizationError as dae:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=str(dae),
        )
    except ValueError as ve:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(ve),
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"DAST scan error: {str(e)}",
        )
