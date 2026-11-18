from fastapi import APIRouter
from pydantic import BaseModel, Field
from typing import Dict, Any, List, Optional
from app.services.infrastructure.shkadov_stellar_thruster import ShkadovStellarThrusterService

router = APIRouter(prefix="/api/infrastructure/shkadov-thruster", tags=["Shkadov Stellar Thruster"])
service = ShkadovStellarThrusterService()


class ModulateThrustRequest(BaseModel):
    mirror_id: Optional[str] = Field("mirror-helios-north-01", description="Statite mirror ID")
    duration_hours: Optional[float] = Field(72.0, description="Duration in hours for thrust burn")


@router.get("/telemetry")
def get_telemetry() -> Dict[str, Any]:
    return service.get_telemetry()


@router.get("/mirrors")
def list_mirrors() -> List[Dict[str, Any]]:
    return service.list_mirrors()


@router.post("/modulate-thrust")
def modulate_thrust(payload: ModulateThrustRequest) -> Dict[str, Any]:
    return service.modulate_thrust(
        mirror_id=payload.mirror_id or "mirror-helios-north-01",
        duration_hours=payload.duration_hours if payload.duration_hours is not None else 72.0,
    )
