from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional
from app.services.security.gravitational_gradient_radar_aperture import GravitationalGradientRadarService

router = APIRouter(prefix="/api/security/gravitational-gradient-radar", tags=["Gravitational Gradient Radar"])
service = GravitationalGradientRadarService()


class SweepAirspaceRequest(BaseModel):
    aperture_id: Optional[str] = "grav-sat-lagrange-l1"
    sector: Optional[str] = "Cislunar High-Mass Transit Vector"


@router.get("/posture")
def get_posture():
    return service.get_posture()


@router.get("/apertures")
def get_apertures():
    return service.list_apertures()


@router.post("/sweep-airspace")
def sweep_airspace(req: SweepAirspaceRequest):
    return service.sweep_airspace(
        aperture_id=req.aperture_id or "grav-sat-lagrange-l1",
        sector=req.sector or "Cislunar High-Mass Transit Vector",
    )
