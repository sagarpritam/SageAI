"""
FastAPI Router for Low Earth Orbit (LEO) Satellite Interconnect & Direct-to-Cell Sovereign Uplink Mesh
"""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from typing import Any, Dict, List, Optional
from app.services.infrastructure.leo_satellite_uplink_mesh import leo_satellite_service

router = APIRouter(prefix="/api/infrastructure/satellite-uplink", tags=["satellite-uplink"])


class SwitchUplinkRequest(BaseModel):
    constellation_id: str = Field(..., description="Target LEO satellite constellation to switch uplink to")
    reason: Optional[str] = Field("MANUAL_OPERATIONAL_SWING", description="Operational justification for orbital switch")


@router.get("/telemetry")
async def get_satellite_telemetry() -> Dict[str, Any]:
    """Retrieve global LEO constellation telemetry, laser crosslinks, and orbital status."""
    return leo_satellite_service.get_telemetry()


@router.get("/constellations")
async def get_satellite_constellations() -> List[Dict[str, Any]]:
    """Retrieve operational status for Starlink, Kuiper, and OneWeb LEO meshes."""
    return leo_satellite_service.get_constellations()


@router.post("/switch-uplink")
async def switch_satellite_uplink(req: SwitchUplinkRequest) -> Dict[str, Any]:
    """Execute seamless sub-15ms optical inter-satellite laser handoff or terrestrial bypass."""
    try:
        return leo_satellite_service.switch_uplink(constellation_id=req.constellation_id, reason=req.reason or "MANUAL_OPERATIONAL_SWING")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
