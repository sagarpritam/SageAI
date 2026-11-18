from fastapi import APIRouter
from pydantic import BaseModel, Field
from typing import Dict, Any, List, Optional
from app.services.infrastructure.planetary_magnetosphere_mesh import PlanetaryMagnetosphereService

router = APIRouter(prefix="/api/infrastructure/planetary-magnetosphere", tags=["Planetary Artificial Magnetosphere Mesh"])
service = PlanetaryMagnetosphereService()


class FieldModulationRequest(BaseModel):
    coil_id: Optional[str] = Field("mag-coil-equatorial-alpha-01", description="Superconducting coil ID")
    current_delta: Optional[float] = Field(2.5, description="Current modulation delta in MegaAmps")


@router.get("/telemetry")
def get_telemetry() -> Dict[str, Any]:
    return service.get_telemetry()


@router.get("/coils")
def list_coils() -> List[Dict[str, Any]]:
    return service.list_coils()


@router.post("/modulate-field")
def modulate_field(payload: FieldModulationRequest) -> Dict[str, Any]:
    return service.modulate_field(
        coil_id=payload.coil_id or "mag-coil-equatorial-alpha-01",
        current_delta=payload.current_delta if payload.current_delta is not None else 2.5,
    )
