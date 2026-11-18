from fastapi import APIRouter
from pydantic import BaseModel, Field
from typing import Dict, Any, List, Optional
from app.services.infrastructure.dyson_swarm_mesh import DysonSwarmService

router = APIRouter(prefix="/api/infrastructure/dyson-swarm", tags=["Dyson Swarm Microwave Mesh"])
service = DysonSwarmService()


class BeamEnergyRequest(BaseModel):
    collector_id: Optional[str] = Field("swarm-ring-inner-01", description="Collector satellite ring ID")
    duration_seconds: Optional[float] = Field(3600.0, description="Beaming duration in seconds")


@router.get("/telemetry")
def get_telemetry() -> Dict[str, Any]:
    return service.get_telemetry()


@router.get("/collectors")
def list_collectors() -> List[Dict[str, Any]]:
    return service.list_collectors()


@router.post("/beam-energy")
def beam_energy(payload: BeamEnergyRequest) -> Dict[str, Any]:
    return service.beam_energy(
        collector_id=payload.collector_id or "swarm-ring-inner-01",
        duration_seconds=payload.duration_seconds if payload.duration_seconds is not None else 3600.0,
    )
