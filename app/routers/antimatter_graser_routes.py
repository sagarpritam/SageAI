from fastapi import APIRouter
from pydantic import BaseModel, Field
from typing import Dict, Any, List, Optional
from app.services.security.antimatter_graser_defense_mesh import AntimatterGraserService

router = APIRouter(prefix="/api/security/antimatter-graser", tags=["Antimatter Graser Defense Mesh"])
service = AntimatterGraserService()


class GraserPulseRequest(BaseModel):
    emitter_id: Optional[str] = Field("graser-emitter-maunakea-01", description="Graser emitter ID")
    target_azimuth: Optional[float] = Field(142.5, description="Target azimuth in degrees")
    target_elevation: Optional[float] = Field(68.2, description="Target elevation in degrees")


@router.get("/posture")
def get_posture() -> Dict[str, Any]:
    return service.get_posture()


@router.get("/emitters")
def list_emitters() -> List[Dict[str, Any]]:
    return service.list_emitters()


@router.post("/fire-pulse")
def fire_pulse(payload: GraserPulseRequest) -> Dict[str, Any]:
    return service.fire_pulse(
        emitter_id=payload.emitter_id or "graser-emitter-maunakea-01",
        target_azimuth=payload.target_azimuth if payload.target_azimuth is not None else 142.5,
        target_elevation=payload.target_elevation if payload.target_elevation is not None else 68.2,
    )
