import logging
import secrets
import time
from datetime import datetime, timedelta, timezone
from typing import Any

from fastapi import APIRouter, Body, Depends, HTTPException, Query, Request, status
from pydantic import BaseModel, Field
from sqlalchemy import desc, func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.agents.analyzer import analyze_findings
from app.core.cache import cache
from app.core.config import settings
from app.core.database import get_db
from app.core.observability import record_scan_observation
from app.core.rate_limit import limiter
from app.core.security import get_current_user
from app.models.finding import Finding, FindingStatus
from app.models.organization import Organization
from app.models.scan import Scan
from app.schemas.scan import (
    FINDING_SCHEMA_VERSION,
    RiskSummary,
    ScanListItem,
    ScanRequest,
    ScanResponse,
    Vulnerability,
    compute_finding_fingerprint,
)
from app.services.asset_inventory.verification_service import (
    extract_target_domain,
    is_target_authorized,
)
from app.services.audit_service import log_audit_event
from app.services.finding_lifecycle_service import (
    apply_finding_status_transition,
    persist_findings_with_lifecycle,
    validate_finding_status,
)
from app.services.risk_engine import calculate_risk
from app.services.scanner_service import run_all_scans
from app.services.subscription import check_scan_limit, get_plan

router = APIRouter(prefix="/scan", tags=["Scanning"])
logger = logging.getLogger("SageAI.scan")


def _to_risk_summary(risk: dict[str, Any]) -> RiskSummary:
    """Build a typed RiskSummary from an untyped risk engine dictionary."""
    return RiskSummary(
        risk_score=int(risk["risk_score"]),
        risk_level=str(risk["risk_level"]),
        total_findings=int(risk["total_findings"]),
    )


def _build_scan_response(
    scan: Scan,
    findings_data: list[dict[str, Any]],
    risk: dict[str, Any],
) -> ScanResponse:
    """Construct a ScanResponse consistently across sync and idempotent returns."""
    return ScanResponse(
        id=scan.id,
        target=scan.target,
        status=scan.status,
        timestamp=scan.created_at,
        findings=[Vulnerability(**f) for f in findings_data] if findings_data else [],
        risk_summary=_to_risk_summary(risk),
        is_authorized=scan.is_authorized,
    )


@router.post("", response_model=ScanResponse, status_code=status.HTTP_201_CREATED)
@limiter.limit(settings.RATE_LIMIT_SCAN)
async def create_scan(
    request: Request,
    payload: ScanRequest,
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Run a security scan against a target URL and persist results."""

    target_url = str(payload.target)
    if not target_url.startswith(("http://", "https://")):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Target must be a valid URL starting with http:// or https://",
        )

    # SSRF & Private IP Target Validation
    from app.core.ssrf import validate_public_url

    is_safe, error_msg = validate_public_url(target_url)
    if not is_safe:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Target URL is not permitted for scanning: {error_msg}",
        )

    # Asset Ownership Verification Check (including domain hierarchy)
    target_domain = extract_target_domain(target_url)
    is_authorized = await is_target_authorized(db, current_user["org"], target_url)

    if payload.allow_active_probes and not is_authorized:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=f"Active vulnerability probing (XSS/SQLi) requires verified asset ownership for '{target_domain}'.",
        )

    # Check scan limit based on org's plan (current calendar month only)
    org_result = await db.execute(
        select(Organization).where(Organization.id == current_user["org"])
    )
    org = org_result.scalar_one_or_none()
    if org:
        # Enforce enterprise verified domains policy if enabled
        if getattr(org, "require_verified_domains", False) and not is_authorized:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"Target domain '{target_domain}' is not verified. Your organization requires verified asset ownership prior to scanning.",
            )

        now = datetime.now(timezone.utc)
        month_start = now.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
        scan_count = await db.execute(
            select(func.count(Scan.id)).where(
                Scan.organization_id == org.id,
                Scan.created_at >= month_start,
            )
        )
        current_scans = scan_count.scalar() or 0
        if not check_scan_limit(org.plan, current_scans):
            plan_limits = get_plan(org.plan)
            max_scans = plan_limits["max_scans_per_month"]
            raise HTTPException(
                status_code=status.HTTP_402_PAYMENT_REQUIRED,
                detail=f"Monthly scan limit reached ({current_scans}/{max_scans}). Upgrade to Pro for unlimited scans.",
            )

    # ── Check Idempotency ─────────────────────────────
    idempotency_key = payload.idempotency_key or request.headers.get("idempotency-key")
    if idempotency_key:
        from app.services.worker.fleet_manager import fleet_manager

        existing_scan = await fleet_manager.check_idempotency(
            db, current_user["org"], idempotency_key
        )
        if existing_scan:
            logger.info(
                f"Returning idempotent existing scan {existing_scan.id} for key {idempotency_key}"
            )
            findings_data = existing_scan.get_findings()
            risk = calculate_risk(findings_data)
            return _build_scan_response(existing_scan, findings_data, risk)

    # Create scan record
    scan = Scan(
        target=target_url,
        user_id=current_user["sub"],
        organization_id=current_user["org"],
        status="running",
        is_authorized=is_authorized,
        idempotency_key=idempotency_key,
        scan_type="deep" if payload.deep_scan else "full",
        stage="init",
        progress=0,
    )
    db.add(scan)
    await db.commit()
    await db.refresh(scan)
    await cache.delete(
        f"org:plan:{current_user['org']}",
        f"org:stats:{current_user['org']}",
    )

    # Audit log scan initiation
    await log_audit_event(
        db=db,
        organization_id=current_user["org"],
        user_id=current_user.get("sub"),
        action="SCAN_STARTED",
        resource_type="scan",
        resource_id=scan.id,
        details={
            "target": target_url,
            "target_domain": target_domain,
            "is_authorized": is_authorized,
            "allow_active_probes": bool(payload.allow_active_probes and is_authorized),
            "idempotency_key": idempotency_key,
            "async_mode": payload.async_mode,
        },
        ip_address=request.client.host if request.client else None,
    )

    # If async_mode requested, dispatch to worker fleet immediately
    if payload.async_mode:
        from app.services.worker.fleet_manager import fleet_manager

        await fleet_manager.dispatch_scan(
            db=db,
            scan_id=scan.id,
            target=target_url,
            org_id=current_user["org"],
            scan_type="deep" if payload.deep_scan else "full",
            idempotency_key=idempotency_key,
            deep_scan=payload.deep_scan,
            allow_active_probes=bool(payload.allow_active_probes and is_authorized),
        )
        return ScanResponse(
            id=scan.id,
            target=scan.target,
            status=scan.status,
            timestamp=scan.created_at,
            findings=[],
            risk_summary=RiskSummary(risk_score=0, risk_level="Low", total_findings=0),
            is_authorized=bool(scan.is_authorized),
        )

    # Run synchronous scans
    formatted_findings = []
    scan_t0 = time.perf_counter()
    try:
        raw_findings = await run_all_scans(
            target_url,
            scan_id=scan.id,
            allow_active_probes=bool(payload.allow_active_probes and is_authorized),
        )

        # Pass raw reconnaissance data to the AI agent to determine actual exploitability
        findings_data = analyze_findings(raw_findings, target=target_url)

        risk = calculate_risk(findings_data)

        # Legacy JSON compliance
        scan.set_findings(findings_data)
        scan.risk_score = risk["risk_score"]
        scan.risk_level = risk["risk_level"]
        scan.status = "completed"
        scan.stage = "completed"
        scan.progress = 100

        # V2 compliance: Store in robust Findings table with lifecycle continuity
        await persist_findings_with_lifecycle(
            db,
            scan_id=scan.id,
            organization_id=str(current_user["org"]),
            target=target_url,
            findings_data=findings_data,
        )
        formatted_findings.extend(findings_data)

        record_scan_observation("completed", "sync", time.perf_counter() - scan_t0)
    except Exception:
        scan.status = "failed"
        risk = {"risk_score": 0, "risk_level": "Low", "total_findings": 0}
        record_scan_observation("failed", "sync", time.perf_counter() - scan_t0)

    await db.commit()
    await db.refresh(scan)
    await cache.delete(
        f"org:plan:{current_user['org']}",
        f"org:stats:{current_user['org']}",
    )

    # Multi-channel alerting (Slack, Discord, Teams, Webhook)
    if scan.status == "completed" and scan.risk_level in ("Critical", "High", "Medium"):
        try:
            from app.services.alerting.dispatcher import dispatch_security_alert

            await dispatch_security_alert(
                db=db,
                organization_id=current_user["org"],
                title=f"Scan Completed: {scan.target} ({scan.risk_level} Risk)",
                target=str(scan.target),
                severity=scan.risk_level.lower(),
                risk_score=float(scan.risk_score or 0.0),
                details=f"Scan completed with {len(formatted_findings)} findings identified. Highest severity: {scan.risk_level}.",
                findings_count=len(formatted_findings),
                metadata={"scan_id": scan.id, "risk_score": scan.risk_score},
            )
        except Exception as alert_err:
            logger.warning(f"Failed to dispatch alerts for scan {scan.id}: {alert_err}")

    return _build_scan_response(scan, formatted_findings, risk)


@router.get("/fleet/status")
async def get_fleet_status(
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Get the real-time operational status of the distributed worker fleet."""
    from app.services.worker.fleet_manager import fleet_manager

    return await fleet_manager.get_fleet_status(db)


@router.post("/{scan_id}/cancel")
async def cancel_scan(
    scan_id: str,
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Cancel an active or queued scan in the worker fleet."""
    from app.services.worker.fleet_manager import fleet_manager

    res = await fleet_manager.cancel_scan(db, scan_id, current_user["org"])
    if not res.get("authorized", True):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=res.get("error", "Scan not found"),
        )
    return res


@router.get("/{scan_id}/progress")
async def get_scan_progress(
    scan_id: str,
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Track progress percentage and current stage of an active scan."""
    query = select(Scan).where(
        Scan.id == scan_id, Scan.organization_id == current_user["org"]
    )
    res = await db.execute(query)
    scan = res.scalar_one_or_none()
    if not scan:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Scan not found"
        )
    return {
        "scan_id": scan.id,
        "target": scan.target,
        "status": scan.status,
        "stage": scan.stage or "init",
        "progress": scan.progress or 0,
        "retry_count": scan.retry_count or 0,
        "celery_task_id": scan.celery_task_id,
        "created_at": scan.created_at,
    }


@router.get("/{scan_id}", response_model=ScanResponse)
@limiter.limit("60/minute")
async def get_scan(
    request: Request,
    scan_id: str,
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Retrieve a specific scan result (scoped to user's organization)."""

    result = await db.execute(
        select(Scan).where(
            Scan.id == scan_id,
            Scan.organization_id == current_user["org"],
        )
    )
    scan = result.scalar_one_or_none()

    if not scan:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Scan not found"
        )

    findings = scan.get_findings()
    risk = calculate_risk(findings)

    report_data = None
    graph_data = None

    if scan.status == "completed":
        from app.agents.reporter import create_report

        try:
            report_data = create_report(findings)
        except Exception:
            report_data = {
                "summary": "Report generation failed or not available.",
                "critical_issues": [],
                "recommendations": [],
            }

        nodes: list[dict[str, Any]] = [
            {
                "id": "target",
                "name": scan.target,
                "val": 20,
                "type": "domain",
                "color": "#10b981",
            }
        ]
        links = []
        for i, f in enumerate(findings):
            node_id = f"finding_{i}"
            f_module = f.get("module", "")
            f_type = f.get("type", "Finding")

            if f_module == "breach_intel":
                ntype = "breach"
                color = "#dc2626"
            elif "port" in f_type.lower() or f_module == "shodan":
                ntype = "port"
                color = "#3b82f6"
            elif f_module == "censys":
                ntype = "cert"
                color = "#a855f7"
            elif f_module == "darkweb":
                ntype = "darkweb"
                color = "#7e22ce"
            elif f_module == "urlhaus":
                ntype = "malware"
                color = "#f43f5e"
            elif f_module in ["spiderfoot", "recon_ng"]:
                ntype = "recon"
                color = "#9ca3af"
            elif f_module == "intelx":
                ntype = "archive"
                color = "#4f46e5"
            else:
                ntype = "vuln"
                color = (
                    "#ef4444"
                    if f.get("severity", "Low").lower() in ["high", "critical"]
                    else "#eab308"
                )

            nodes.append(
                {
                    "id": node_id,
                    "name": f_type,
                    "val": 10,
                    "type": ntype,
                    "color": color,
                    "data": f if isinstance(f, dict) else dict(f),
                }
            )
            links.append({"source": "target", "target": node_id})
        graph_data = {"nodes": nodes, "links": links}

    return ScanResponse(
        id=scan.id,
        target=scan.target,
        status=scan.status,
        timestamp=scan.created_at,
        findings=[Vulnerability(**f) for f in findings],
        analyzed_findings=list(findings),
        risk_summary=_to_risk_summary(risk),
        report=report_data,
        graph=graph_data,
    )


@router.get("/{scan_id}/report")
@limiter.limit("30/minute")
async def get_scan_report(
    request: Request,
    scan_id: str,
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Generate an AI executive report for a completed scan."""
    from app.agents.reporter import create_report

    result = await db.execute(
        select(Scan).where(
            Scan.id == scan_id,
            Scan.organization_id == current_user["org"],
        )
    )
    scan = result.scalar_one_or_none()

    if not scan:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Scan not found"
        )

    if scan.status != "completed":
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"Scan is still '{scan.status}'. Report is only available for completed scans.",
        )

    findings = scan.get_findings()
    if not findings:
        return {
            "scan_id": scan_id,
            "report": {
                "summary": "No findings to report.",
                "critical_issues": [],
                "recommendations": [
                    "Target appears clean. Schedule periodic re-scans."
                ],
            },
        }

    report = create_report(findings)
    return {
        "scan_id": scan_id,
        "target": scan.target,
        "risk_score": scan.risk_score,
        "risk_level": scan.risk_level,
        "report": report,
    }


def _serialize_finding(f: Finding) -> dict[str, Any]:
    return {
        "id": f.id,
        "schema_version": f.schema_version or FINDING_SCHEMA_VERSION,
        "fingerprint": f.fingerprint
        or compute_finding_fingerprint(f.title, f.asset_identified or ""),
        "title": f.title,
        "description": f.description,
        "severity": f.severity.value
        if hasattr(f.severity, "value")
        else str(f.severity),
        "cvss_score": f.cvss_score,
        "status": f.status.value if hasattr(f.status, "value") else str(f.status),
        "assigned_to": f.assigned_to,
        "resolved_at": f.resolved_at.isoformat() if f.resolved_at else None,
        "notes": f.notes,
        "asset_identified": f.asset_identified,
        "source": f.source,
        "evidence_type": f.evidence_type,
        "confidence": f.confidence,
        "remediation_steps": f.remediation_steps,
        "evidence": f.evidence,
        "created_at": f.created_at,
    }


@router.get("/{scan_id}/findings", response_model=list[dict])
@limiter.limit("60/minute")
async def get_scan_findings(
    request: Request,
    scan_id: str,
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Retrieve granular findings linked to a specific scan."""

    # 1. Verify org ownership of scan
    result = await db.execute(
        select(Scan).where(
            Scan.id == scan_id,
            Scan.organization_id == current_user["org"],
        )
    )
    if not result.scalar_one_or_none():
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Scan not found"
        )

    # 2. Extract detailed findings
    f_result = await db.execute(
        select(Finding)
        .where(Finding.scan_id == str(scan_id))
        .order_by(desc(Finding.severity))
        .limit(500)
    )
    findings = f_result.scalars().all()

    return [_serialize_finding(f) for f in findings]


@router.get("/{scan_id}/diff/{other_scan_id}")
@limiter.limit("60/minute")
async def compare_scans_by_fingerprint(
    request: Request,
    scan_id: str,
    other_scan_id: str,
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Compare two org-scoped scans using stable finding fingerprints."""
    scans_res = await db.execute(
        select(Scan).where(
            Scan.id.in_([scan_id, other_scan_id]),
            Scan.organization_id == current_user["org"],
        )
    )
    found_scans = {s.id: s for s in scans_res.scalars().all()}
    if scan_id not in found_scans or other_scan_id not in found_scans:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="One or both scans not found",
        )

    base_rows = (
        (await db.execute(select(Finding).where(Finding.scan_id == scan_id).limit(500)))
        .scalars()
        .all()
    )
    head_rows = (
        (
            await db.execute(
                select(Finding).where(Finding.scan_id == other_scan_id).limit(500)
            )
        )
        .scalars()
        .all()
    )

    base_map = {
        (_serialize_finding(f)["fingerprint"]): _serialize_finding(f) for f in base_rows
    }
    head_map = {
        (_serialize_finding(f)["fingerprint"]): _serialize_finding(f) for f in head_rows
    }

    added = [v for k, v in head_map.items() if k not in base_map]
    resolved = [v for k, v in base_map.items() if k not in head_map]
    unchanged = [v for k, v in head_map.items() if k in base_map]

    return {
        "schema_version": FINDING_SCHEMA_VERSION,
        "baseline_scan_id": scan_id,
        "target_scan_id": other_scan_id,
        "added_count": len(added),
        "resolved_count": len(resolved),
        "unchanged_count": len(unchanged),
        "added": added,
        "resolved": resolved,
        "unchanged": unchanged,
    }


class FindingStatusUpdate(BaseModel):
    status: str = Field(
        ...,
        description="Lifecycle status: new, confirmed, in_progress, fixed, accepted_risk, false_positive, reopened",
    )
    assigned_to: str | None = None
    notes: str | None = None


class BulkFindingStatusUpdate(BaseModel):
    finding_ids: list[str] = Field(..., min_length=1, max_length=200)
    status: str = Field(
        ...,
        description="Lifecycle status: new, confirmed, in_progress, fixed, accepted_risk, false_positive, reopened",
    )
    assigned_to: str | None = None
    notes: str | None = None


@router.patch("/{scan_id}/findings/bulk-status")
@limiter.limit("30/minute")
async def bulk_update_finding_status(
    request: Request,
    scan_id: str,
    payload: BulkFindingStatusUpdate,
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Bulk update lifecycle status for multiple findings within a tenant-owned scan."""
    scan_res = await db.execute(
        select(Scan).where(
            Scan.id == scan_id,
            Scan.organization_id == current_user["org"],
        )
    )
    if not scan_res.scalar_one_or_none():
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Scan not found"
        )

    try:
        new_status = validate_finding_status(payload.status)
    except ValueError as exc:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc)
        ) from exc

    unique_ids = list(
        dict.fromkeys(fid.strip() for fid in payload.finding_ids if fid.strip())
    )
    if not unique_ids:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="At least one finding_id is required.",
        )

    f_res = await db.execute(
        select(Finding).where(
            Finding.scan_id == scan_id,
            Finding.id.in_(unique_ids),
        )
    )
    findings = list(f_res.scalars().all())
    if not findings:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No matching findings found for this scan",
        )

    updated_items = []
    for finding in findings:
        apply_finding_status_transition(
            finding,
            new_status,
            assigned_to=payload.assigned_to,
            notes=payload.notes,
        )
        updated_items.append(_serialize_finding(finding))

    await db.commit()

    await log_audit_event(
        db=db,
        organization_id=current_user["org"],
        user_id=current_user.get("sub"),
        action="FINDING_BULK_STATUS_CHANGED",
        resource_type="scan",
        resource_id=scan_id,
        details={
            "finding_ids": [f.id for f in findings],
            "updated_count": len(findings),
            "new_status": new_status.value,
            "assigned_to": payload.assigned_to,
        },
        ip_address=request.client.host if request.client else None,
    )

    return {
        "scan_id": scan_id,
        "updated_count": len(findings),
        "status": new_status.value,
        "findings": updated_items,
    }


@router.patch("/{scan_id}/findings/{finding_id}/status")
@limiter.limit("60/minute")
async def update_finding_status(
    request: Request,
    scan_id: str,
    finding_id: str,
    payload: FindingStatusUpdate,
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Update lifecycle status of a finding with strict tenant verification and audit logging."""
    # 1. Enforce tenant isolation on parent scan
    scan_res = await db.execute(
        select(Scan).where(
            Scan.id == scan_id,
            Scan.organization_id == current_user["org"],
        )
    )
    scan = scan_res.scalar_one_or_none()
    if not scan:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Scan not found"
        )

    # 2. Find finding linked to this scan
    f_res = await db.execute(
        select(Finding).where(
            Finding.id == finding_id,
            Finding.scan_id == scan_id,
        )
    )
    finding = f_res.scalar_one_or_none()
    if not finding:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Finding not found"
        )

    # 3. Validate status
    try:
        new_status = validate_finding_status(payload.status)
    except ValueError as exc:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(exc),
        ) from exc

    old_status = apply_finding_status_transition(
        finding,
        new_status,
        assigned_to=payload.assigned_to,
        notes=payload.notes,
    )

    await db.commit()
    await db.refresh(finding)

    # Record verified exploit vs false-positive telemetry when triaged
    if new_status in (
        FindingStatus.confirmed,
        FindingStatus.accepted_risk,
        FindingStatus.false_positive,
        FindingStatus.fixed,
    ):
        from app.services.growth.telemetry_flywheel import record_exploit_outcome

        await record_exploit_outcome(
            db=db,
            org_id=current_user["org"],
            vulnerability_type=finding.title,
            severity=finding.severity.value
            if hasattr(finding.severity, "value")
            else str(finding.severity),
            poc_verified=new_status in (FindingStatus.confirmed, FindingStatus.fixed),
            is_false_positive=(new_status == FindingStatus.false_positive),
            verification_method="human_triage",
            scan_id=scan_id,
            finding_id=finding.id,
        )

    # 4. Record audit event
    await log_audit_event(
        db=db,
        organization_id=current_user["org"],
        user_id=current_user.get("sub"),
        action="FINDING_STATUS_CHANGED",
        resource_type="finding",
        resource_id=finding.id,
        details={
            "scan_id": scan_id,
            "old_status": old_status,
            "new_status": new_status.value,
            "assigned_to": finding.assigned_to,
        },
        ip_address=request.client.host if request.client else None,
    )

    return {
        "id": finding.id,
        "scan_id": finding.scan_id,
        "title": finding.title,
        "status": finding.status.value
        if hasattr(finding.status, "value")
        else str(finding.status),
        "assigned_to": finding.assigned_to,
        "resolved_at": finding.resolved_at.isoformat() if finding.resolved_at else None,
        "notes": finding.notes,
    }


@router.get("s", response_model=list[ScanListItem])
@limiter.limit("60/minute")
async def list_scans(
    request: Request,
    limit: int = Query(default=200, ge=1, le=500),
    offset: int = Query(default=0, ge=0),
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """List all scans for the current user's organization (multi-tenant)."""

    result = await db.execute(
        select(
            Scan.id,
            Scan.target,
            Scan.status,
            Scan.risk_score,
            Scan.risk_level,
            Scan.is_authorized,
            Scan.created_at,
        )
        .where(Scan.organization_id == current_user["org"])
        .order_by(Scan.created_at.desc())
        .offset(offset)
        .limit(limit)
    )
    rows = result.all()

    return [
        ScanListItem(
            id=row.id,
            target=row.target,
            status=row.status,
            risk_score=row.risk_score,
            risk_level=row.risk_level,
            is_authorized=bool(row.is_authorized),
            created_at=row.created_at,
        )
        for row in rows
    ]


class ShareLinkRequest(BaseModel):
    """Optional configuration when generating a public share link."""

    expires_in_hours: int = Field(
        default=168,
        ge=1,
        le=720,
        description="Validity duration in hours (default 7 days, max 30 days)",
    )


def is_share_token_active(scan: Scan) -> bool:
    """Return True if a scan's public share link exists, is unrevoked, and unexpired."""
    if not scan.share_token or scan.share_revoked_at is not None:
        return False
    if scan.share_expires_at is None:
        return True
    exp = scan.share_expires_at
    if exp.tzinfo is None:
        exp = exp.replace(tzinfo=timezone.utc)
    return exp > datetime.now(timezone.utc)


@router.post("/{scan_id}/share")
@limiter.limit("30/minute")
async def generate_share_link(
    request: Request,
    scan_id: str,
    payload: ShareLinkRequest | None = Body(default=None),
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Generate or refresh a time-bounded public share token for a scan."""
    result = await db.execute(
        select(Scan).where(
            Scan.id == scan_id, Scan.organization_id == current_user["org"]
        )
    )
    scan = result.scalar_one_or_none()
    if not scan:
        raise HTTPException(status_code=404, detail="Scan not found")

    ttl_hours = payload.expires_in_hours if payload is not None else 168
    now = datetime.now(timezone.utc)
    scan.share_token = secrets.token_urlsafe(32)
    scan.share_revoked_at = None
    scan.share_expires_at = now + timedelta(hours=ttl_hours)
    await db.commit()

    await log_audit_event(
        db=db,
        organization_id=current_user["org"],
        user_id=current_user.get("sub"),
        action="SCAN_SHARE_CREATED",
        resource_type="scan",
        resource_id=scan.id,
        details={"expires_in_hours": ttl_hours},
        ip_address=request.client.host if request.client else None,
    )

    return {
        "share_token": scan.share_token,
        "expires_at": scan.share_expires_at.isoformat(),
    }


@router.delete("/{scan_id}/share")
@limiter.limit("30/minute")
async def revoke_share_link(
    request: Request,
    scan_id: str,
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Immediately revoke an active public share link for a scan."""
    result = await db.execute(
        select(Scan).where(
            Scan.id == scan_id, Scan.organization_id == current_user["org"]
        )
    )
    scan = result.scalar_one_or_none()
    if not scan:
        raise HTTPException(status_code=404, detail="Scan not found")

    old_token = scan.share_token
    scan.share_token = None
    scan.share_revoked_at = datetime.now(timezone.utc)
    scan.share_expires_at = None
    await db.commit()

    if old_token:
        await cache.delete(f"badge:scan:{old_token}")

    await log_audit_event(
        db=db,
        organization_id=current_user["org"],
        user_id=current_user.get("sub"),
        action="SCAN_SHARE_REVOKED",
        resource_type="scan",
        resource_id=scan.id,
        ip_address=request.client.host if request.client else None,
    )

    return {"status": "revoked", "scan_id": scan.id}


@router.get("/public/{share_token}")
@limiter.limit("60/minute")
async def get_public_scan(
    request: Request,
    share_token: str,
    db: AsyncSession = Depends(get_db),
):
    """Fetch redacted public scan results using an active, unexpired share token."""
    from app.utils.sanitize import redact_finding_for_public

    if not share_token or not share_token.strip():
        raise HTTPException(
            status_code=404, detail="Scan not found or share link is invalid."
        )

    result = await db.execute(select(Scan).where(Scan.share_token == share_token))
    scan = result.scalar_one_or_none()

    if not scan or not is_share_token_active(scan):
        raise HTTPException(
            status_code=404,
            detail="Scan not found or share link is invalid or expired.",
        )

    await log_audit_event(
        db=db,
        organization_id=scan.organization_id,
        action="SCAN_SHARE_ACCESSED",
        resource_type="scan",
        resource_id=scan.id,
        ip_address=request.client.host if request.client else None,
    )

    raw_findings = scan.get_findings() or []
    safe_findings = [
        redact_finding_for_public(f) for f in raw_findings if isinstance(f, dict)
    ]
    risk = {"risk_score": scan.risk_score, "risk_level": scan.risk_level}

    return {
        "target": scan.target,
        "status": scan.status,
        "timestamp": scan.created_at,
        "expires_at": scan.share_expires_at,
        "risk_summary": risk,
        "findings": safe_findings,
    }
