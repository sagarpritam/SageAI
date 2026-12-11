"""
SageAI 2.0 — Asset Inventory Routes
REST API for Attack Surface Management.
"""

import csv
import io
import json
import logging
from datetime import datetime
from typing import Any, List, Optional

from fastapi import APIRouter, BackgroundTasks, Depends, HTTPException, Query, Request
from fastapi.responses import Response
from sqlalchemy import and_, desc, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import AsyncSessionLocal, get_db
from app.core.rate_limit import limiter
from app.core.security import get_current_user, require_role
from app.core.ssrf import normalize_and_validate_http_target
from app.models.asset import Asset, AssetStatus, AssetType
from app.schemas.asset import DiscoveryRequest
from app.services.asset_inventory.asset_discovery_service import discover_assets
from app.services.asset_inventory.verification_service import extract_target_domain
from app.services.audit_service import log_audit_event

router = APIRouter(prefix="/assets", tags=["Asset Inventory"])
logger = logging.getLogger("sageai.asset_routes")


def _parse_asset(a: Asset) -> dict:
    return {
        "id": a.id,
        "org_id": a.org_id,
        "asset_type": a.asset_type,
        "value": a.value,
        "ip_address": a.ip_address,
        "open_ports": json.loads(a.open_ports or "[]"),
        "technologies": json.loads(a.technologies or "[]"),
        "http_status": a.http_status,
        "http_title": a.http_title,
        "risk_score": a.risk_score,
        "risk_level": a.risk_level,
        "status": a.status,
        "first_seen": a.first_seen.isoformat() if a.first_seen else None,
        "last_seen": a.last_seen.isoformat() if a.last_seen else None,
        "discovered_in_scan": a.discovered_in_scan,
        "is_verified": bool(a.is_verified),
        "verification_token": a.verification_token,
        "verification_method": a.verification_method,
        "verified_at": a.verified_at.isoformat() if a.verified_at else None,
    }


async def _run_discovery_background(
    org_id: str, target_domain: str, scan_id: Optional[str]
) -> None:
    """Run asset discovery in an independent session after request completion."""
    try:
        async with AsyncSessionLocal() as bg_db:
            await discover_assets(org_id, target_domain, bg_db, scan_id)
            await bg_db.commit()
    except Exception as exc:
        logger.warning(
            "Background asset discovery failed for %s: %s", target_domain, exc
        )


def _escape_csv_cell(value: Any) -> str:
    """Prevent spreadsheet CSV formula injection by prefixing trigger chars."""
    raw = str(value if value is not None else "")
    if raw.startswith(("=", "+", "-", "@", "\t", "\r")):
        return f"'{raw}"
    return raw


def _apply_asset_filters(
    org_id: str,
    *,
    asset_type: Optional[str] = None,
    risk_level: Optional[str] = None,
    status: Optional[str] = None,
    is_verified: Optional[bool] = None,
    q: Optional[str] = None,
):
    stmt = select(Asset).where(Asset.organization_id == org_id)
    if asset_type:
        stmt = stmt.where(Asset.asset_type == asset_type)
    if risk_level:
        stmt = stmt.where(Asset.risk_level == risk_level)
    if status:
        stmt = stmt.where(Asset.status == status)
    if is_verified is not None:
        stmt = stmt.where(Asset.is_verified == is_verified)
    if q and q.strip():
        escaped = (
            q.strip().replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_")
        )
        stmt = stmt.where(Asset.value.ilike(f"%{escaped}%", escape="\\"))
    return stmt


@router.post("/discover", summary="Trigger Asset Discovery")
@limiter.limit("10/minute")
async def trigger_discovery(
    request: Request,
    req: DiscoveryRequest,
    background_tasks: BackgroundTasks,
    db: AsyncSession = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """
    Trigger full attack surface discovery for a root domain.
    Runs the full pipeline: crt.sh -> DNS -> Shodan -> HTTP probe -> risk scoring -> DB upsert.
    """
    org_id = current_user["org"]
    if not org_id:
        raise HTTPException(status_code=400, detail="User has no organization")

    try:
        validated_url = normalize_and_validate_http_target(req.target)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    target_domain = extract_target_domain(validated_url)

    await log_audit_event(
        db=db,
        organization_id=org_id,
        user_id=current_user.get("sub"),
        action="ASSET_DISCOVERY_STARTED",
        resource_type="asset",
        resource_id=target_domain,
        details={"target": target_domain, "mode": "async"},
    )
    await db.commit()

    background_tasks.add_task(
        _run_discovery_background, org_id, target_domain, req.scan_id
    )
    return {
        "status": "discovery_started",
        "target": target_domain,
        "message": f"Asset discovery started for {target_domain}. Check /assets/summary for results.",
    }


@router.post("/discover/sync", summary="Trigger Asset Discovery (Synchronous)")
@limiter.limit("10/minute")
async def trigger_discovery_sync(
    request: Request,
    req: DiscoveryRequest,
    db: AsyncSession = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """
    Synchronous asset discovery — waits for completion and returns full summary.
    Best for smaller target domains (< 20 subdomains).
    """
    org_id = current_user["org"]
    if not org_id:
        raise HTTPException(status_code=400, detail="User has no organization")

    try:
        validated_url = normalize_and_validate_http_target(req.target)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    target_domain = extract_target_domain(validated_url)

    try:
        await log_audit_event(
            db=db,
            organization_id=org_id,
            user_id=current_user.get("sub"),
            action="ASSET_DISCOVERY_STARTED",
            resource_type="asset",
            resource_id=target_domain,
            details={"target": target_domain, "mode": "sync"},
        )
        summary = await discover_assets(org_id, target_domain, db, req.scan_id)
        return summary
    except Exception as e:
        logger.error(f"Discovery failed: {e}")
        raise HTTPException(status_code=500, detail=f"Discovery failed: {str(e)}")


@router.get("/summary", summary="Get Asset Inventory Summary")
async def get_asset_summary(
    db: AsyncSession = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """Returns aggregated counts for the organization's attack surface."""
    org_id = current_user["org"]
    result = await db.execute(
        select(
            Asset.asset_type, Asset.risk_level, Asset.status, Asset.first_seen
        ).where(Asset.organization_id == org_id)
    )
    assets = result.all()

    from datetime import timedelta, timezone

    now = datetime.now(timezone.utc)
    yesterday = now - timedelta(hours=24)

    def _to_dt(v):
        if v is None:
            return now
        if hasattr(v, "tzinfo") and v.tzinfo is None:
            return v.replace(tzinfo=timezone.utc)
        return v

    return {
        "total": len(assets),
        "domains": sum(1 for a in assets if a[0] == AssetType.domain),
        "subdomains": sum(1 for a in assets if a[0] == AssetType.subdomain),
        "ips": sum(1 for a in assets if a[0] == AssetType.ip),
        "servers": sum(1 for a in assets if a[0] == AssetType.server),
        "apis": sum(1 for a in assets if a[0] == AssetType.api),
        "cloud_resources": sum(1 for a in assets if a[0] == AssetType.cloud_resource),
        "high_risk": sum(1 for a in assets if a[1] in ("High", "Critical")),
        "critical": sum(1 for a in assets if a[1] == "Critical"),
        "active": sum(1 for a in assets if a[2] == AssetStatus.active),
        "stale": sum(1 for a in assets if a[2] == AssetStatus.stale),
        "new_last_24h": sum(1 for a in assets if _to_dt(a[3]) >= yesterday),
    }


@router.get("", summary="List All Assets")
async def list_assets(
    asset_type: Optional[str] = Query(None),
    risk_level: Optional[str] = Query(None),
    status: Optional[str] = Query(None),
    is_verified: Optional[bool] = Query(None),
    q: Optional[str] = Query(None, max_length=128),
    limit: int = Query(100, le=500),
    offset: int = Query(0),
    db: AsyncSession = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """List discovered assets filtered by type, risk level, status, verification, and search."""
    org_id = current_user["org"]
    stmt = (
        _apply_asset_filters(
            org_id,
            asset_type=asset_type,
            risk_level=risk_level,
            status=status,
            is_verified=is_verified,
            q=q,
        )
        .order_by(desc(Asset.risk_score))
        .offset(offset)
        .limit(limit)
    )
    result = await db.execute(stmt)
    assets = result.scalars().all()
    return [_parse_asset(a) for a in assets]


@router.get("/export", summary="Export Filtered Asset Inventory")
async def export_assets(
    format: str = Query("csv", description="Export format: csv or json"),
    asset_type: Optional[str] = Query(None),
    risk_level: Optional[str] = Query(None),
    status: Optional[str] = Query(None),
    is_verified: Optional[bool] = Query(None),
    q: Optional[str] = Query(None, max_length=128),
    db: AsyncSession = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """Export organization asset inventory as formula-safe CSV or JSON."""
    fmt = format.strip().lower()
    if fmt not in ("csv", "json"):
        raise HTTPException(status_code=400, detail="Format must be csv or json")

    org_id = current_user["org"]
    stmt = (
        _apply_asset_filters(
            org_id,
            asset_type=asset_type,
            risk_level=risk_level,
            status=status,
            is_verified=is_verified,
            q=q,
        )
        .order_by(desc(Asset.risk_score))
        .limit(500)
    )
    rows: List[Asset] = list((await db.execute(stmt)).scalars().all())
    parsed = [_parse_asset(a) for a in rows]

    if fmt == "json":
        return Response(
            content=json.dumps({"count": len(parsed), "assets": parsed}, indent=2),
            media_type="application/json",
            headers={
                "Content-Disposition": 'attachment; filename="sageai-assets.json"'
            },
        )

    buf = io.StringIO()
    writer = csv.writer(buf)
    writer.writerow(
        [
            "id",
            "value",
            "asset_type",
            "risk_level",
            "risk_score",
            "is_verified",
            "verification_method",
            "status",
            "ip_address",
            "last_seen",
        ]
    )
    for item in parsed:
        writer.writerow(
            [
                _escape_csv_cell(item["id"]),
                _escape_csv_cell(item["value"]),
                _escape_csv_cell(item["asset_type"]),
                _escape_csv_cell(item["risk_level"]),
                _escape_csv_cell(item["risk_score"]),
                _escape_csv_cell(item["is_verified"]),
                _escape_csv_cell(item["verification_method"]),
                _escape_csv_cell(item["status"]),
                _escape_csv_cell(item["ip_address"]),
                _escape_csv_cell(item["last_seen"]),
            ]
        )

    return Response(
        content=buf.getvalue(),
        media_type="text/csv; charset=utf-8",
        headers={"Content-Disposition": 'attachment; filename="sageai-assets.csv"'},
    )


@router.get("/high-risk", summary="Get High Risk Assets")
async def get_high_risk_assets(
    db: AsyncSession = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """Return Critical and High risk assets sorted by risk score."""
    org_id = current_user["org"]
    result = await db.execute(
        select(Asset)
        .where(
            and_(
                Asset.organization_id == org_id,
                Asset.risk_level.in_(["Critical", "High"]),
            )
        )
        .order_by(desc(Asset.risk_score))
        .limit(50)
    )
    assets = result.scalars().all()
    return [_parse_asset(a) for a in assets]


@router.get("/new", summary="Recently Discovered Assets")
async def get_new_assets(
    hours: int = Query(24, ge=1, le=168),
    db: AsyncSession = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """Assets discovered in the last N hours."""
    from datetime import timedelta, timezone

    org_id = current_user["org"]
    cutoff = datetime.now(timezone.utc) - timedelta(hours=hours)

    result = await db.execute(
        select(Asset)
        .where(and_(Asset.organization_id == org_id, Asset.first_seen >= cutoff))
        .order_by(desc(Asset.first_seen))
        .limit(100)
    )
    assets = result.scalars().all()
    return [_parse_asset(a) for a in assets]


@router.get("/{asset_id}", summary="Get Asset Detail")
async def get_asset(
    asset_id: str,
    db: AsyncSession = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """Get full detail for a specific asset including Shodan/SSL data."""
    result = await db.execute(
        select(Asset).where(
            and_(Asset.id == asset_id, Asset.organization_id == current_user["org"])
        )
    )
    asset = result.scalar_one_or_none()
    if not asset:
        raise HTTPException(status_code=404, detail="Asset not found")

    data = _parse_asset(asset)
    data["shodan_data"] = json.loads(asset.shodan_data or "{}")
    data["ssl_info"] = json.loads(asset.ssl_info or "{}")
    data["dns_records"] = json.loads(asset.dns_records or "{}")
    data["risk_summary"] = json.loads(asset.risk_summary or "{}")
    return data


@router.delete("/{asset_id}", summary="Delete Asset")
@limiter.limit("30/minute")
async def delete_asset(
    request: Request,
    asset_id: str,
    db: AsyncSession = Depends(get_db),
    current_user: dict = Depends(require_role("admin")),
):
    """Remove a discovered asset from inventory."""
    result = await db.execute(
        select(Asset).where(
            and_(Asset.id == asset_id, Asset.organization_id == current_user["org"])
        )
    )
    asset = result.scalar_one_or_none()
    if not asset:
        raise HTTPException(status_code=404, detail="Asset not found")
    deleted_domain = asset.value
    deleted_type = asset.asset_type
    await db.delete(asset)
    await log_audit_event(
        db=db,
        organization_id=current_user["org"],
        user_id=current_user.get("sub"),
        action="ASSET_DELETED",
        resource_type="asset",
        resource_id=asset_id,
        details={"domain": deleted_domain, "asset_type": deleted_type},
    )
    await db.commit()

    return {"status": "deleted", "id": asset_id}


@router.get("/{asset_id}/challenge", summary="Get Asset Verification Challenge")
async def get_asset_challenge(
    asset_id: str,
    db: AsyncSession = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """Retrieve DNS TXT and HTTP file challenge instructions to verify asset ownership."""
    result = await db.execute(
        select(Asset).where(
            and_(Asset.id == asset_id, Asset.organization_id == current_user["org"])
        )
    )
    asset = result.scalar_one_or_none()
    if not asset:
        raise HTTPException(status_code=404, detail="Asset not found")

    from app.services.asset_inventory.verification_service import (
        get_challenge_instructions,
    )

    instructions = get_challenge_instructions(asset)
    await db.commit()
    return instructions


@router.post("/{asset_id}/verify", summary="Verify Asset Ownership")
async def verify_asset_endpoint(
    asset_id: str,
    method: Optional[str] = Query(
        default=None, description="dns or http (checks both if omitted)"
    ),
    db: AsyncSession = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    """Execute live DNS TXT or HTTP file challenge checks to verify domain ownership."""
    result = await db.execute(
        select(Asset).where(
            and_(Asset.id == asset_id, Asset.organization_id == current_user["org"])
        )
    )
    asset = result.scalar_one_or_none()
    if not asset:
        raise HTTPException(status_code=404, detail="Asset not found")

    from app.services.asset_inventory.verification_service import verify_asset_ownership

    success, message = await verify_asset_ownership(db, asset, method=method)
    if not success:
        raise HTTPException(status_code=400, detail=message)

    await log_audit_event(
        db=db,
        organization_id=current_user["org"],
        user_id=current_user.get("sub"),
        action="ASSET_VERIFIED",
        resource_type="asset",
        resource_id=asset.id,
        details={
            "domain": asset.value,
            "method": asset.verification_method,
        },
    )

    return {
        "status": "verified",
        "asset_id": asset.id,
        "domain": asset.value,
        "method": asset.verification_method,
        "verified_at": asset.verified_at.isoformat() if asset.verified_at else None,
        "message": message,
    }
