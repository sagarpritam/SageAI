from fastapi import APIRouter
from pydantic import BaseModel, Field
from typing import Dict, Any, List, Optional
from app.services.infrastructure.laser_thermal_propulsion_grid import LaserThermalPropulsionService

router = APIRouter(prefix="/api/infrastructure/laser-thermal-propulsion", tags=["Laser Thermal Propulsion Highway"])
service = LaserThermalPropulsionService()


class BeamPropulsionRequest(BaseModel):
    array_id: Optional[str] = Field("laser-array-atacama-01", description="Laser phased array ID")
    payload_tons: Optional[float] = Field(22.5, description="Payload in metric tons")


@router.get("/telemetry")
def get_telemetry() -> Dict[str, Any]:
    return service.get_telemetry()


@router.get("/arrays")
def list_arrays() -> List[Dict[str, Any]]:
    return service.list_arrays()


@router.post("/beam-propulsion")
def beam_propulsion(payload: BeamPropulsionRequest) -> Dict[str, Any]:
    return service.beam_propulsion(
        array_id=payload.array_id or "laser-array-atacama-01",
        payload_tons=payload.payload_tons if payload.payload_tons is not None else 22.5,
    )
