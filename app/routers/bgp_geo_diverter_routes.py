"""
FastAPI Routes for Autonomous BGP Anycast Geo-Diverter & IXP Peering.
"""

from typing import Optional
from fastapi import APIRouter
from pydantic import BaseModel
from app.services.infrastructure.bgp_geo_diverter import bgp_geo_diverter

router = APIRouter(prefix="/api/infrastructure/geo-diverter", tags=["BGP Geo Diverter"])


class TriggerDivertRequest(BaseModel):
    transit_id: str = "TRANSIT-AS3356-LUMEN"
    reason: str = "Jitter threshold exceeded (>15ms)"


class RestoreTransitRequest(BaseModel):
    transit_id: str = "TRANSIT-AS3356-LUMEN"


@router.get("/transits")
async def list_monitored_transits():
    """List upstream ISP transit ASNs, packet loss rates, and primary IXP backup paths."""
    return bgp_geo_diverter.list_transits()


@router.get("/status")
async def get_diverter_status():
    """Get overall divert status, convergence metrics, and active IXP route mappings."""
    return bgp_geo_diverter.get_status()


@router.post("/trigger-divert")
async def trigger_bgp_divert(payload: TriggerDivertRequest):
    """Execute dynamic BGP AS-path prepend and swing ingress traffic to backup IXP."""
    return bgp_geo_diverter.trigger_divert(
        transit_id=payload.transit_id,
        reason=payload.reason
    )


@router.post("/restore")
async def restore_bgp_transit(payload: RestoreTransitRequest):
    """Restore transit route back to direct Tier-1 ISP ASN transit."""
    return bgp_geo_diverter.restore_transit(transit_id=payload.transit_id)
