from fastapi import APIRouter
from pydantic import BaseModel, Field
from typing import Dict, Any, List, Optional
from app.services.infrastructure.planetary_core_thermoelectric import PlanetaryCoreThermoelectricService

router = APIRouter(prefix="/api/infrastructure/planetary-core-thermoelectric", tags=["Planetary Core Thermoelectric Ring"])
service = PlanetaryCoreThermoelectricService()


class CoreHarvestRequest(BaseModel):
    ring_id: Optional[str] = Field("ring-moho-pacific-01", description="Superconducting Moho ring ID")
    extraction_duration_hours: Optional[float] = Field(24.0, description="Extraction duration in hours")


@router.get("/telemetry")
def get_telemetry() -> Dict[str, Any]:
    return service.get_telemetry()


@router.get("/rings")
def list_rings() -> List[Dict[str, Any]]:
    return service.list_rings()


@router.post("/harvest-core")
def harvest_core(payload: CoreHarvestRequest) -> Dict[str, Any]:
    return service.harvest_core(
        ring_id=payload.ring_id or "ring-moho-pacific-01",
        extraction_duration_hours=payload.extraction_duration_hours if payload.extraction_duration_hours is not None else 24.0,
    )
