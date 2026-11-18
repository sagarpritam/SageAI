from typing import Any, Dict, List, Optional
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.services.security.terahertz_stealth_radar_aperture import TerahertzStealthRadarService

router = APIRouter(prefix="/api/security/terahertz-stealth-radar", tags=["Terahertz Stealth Radar"])
service = TerahertzStealthRadarService()


class ScanAirspaceRequest(BaseModel):
    aperture_id: str = Field(..., description="Target Terahertz Radar Aperture Station ID")
    scan_sector: Optional[str] = Field(
        "Arctic High-Latitude Ingress Corridor", description="Airspace surveillance target sector"
    )


@router.get("/posture")
def get_terahertz_radar_posture() -> Dict[str, Any]:
    try:
        return service.get_posture()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/apertures")
def list_radar_apertures() -> List[Dict[str, Any]]:
    try:
        return service.list_apertures()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/scan-airspace")
def scan_counter_stealth_airspace(req: ScanAirspaceRequest) -> Dict[str, Any]:
    try:
        return service.scan_airspace(
            aperture_id=req.aperture_id,
            scan_sector=req.scan_sector or "Arctic High-Latitude Ingress Corridor",
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
