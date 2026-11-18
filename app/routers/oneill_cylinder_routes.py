from fastapi import APIRouter
from pydantic import BaseModel, Field
from typing import Dict, Any, List, Optional
from app.services.infrastructure.oneill_cylinder_biome import ONeillCylinderBiomeService

router = APIRouter(prefix="/api/infrastructure/oneill-cylinder", tags=["O'Neill Cylinder Closed-Cycle Biome"])
service = ONeillCylinderBiomeService()


class CycleAtmosphereRequest(BaseModel):
    habitat_id: Optional[str] = Field("oneill-habitat-alpha-01", description="O'Neill Cylinder habitat ID")
    target_humidity_pct: Optional[float] = Field(50.0, description="Target biome relative humidity percentage")


@router.get("/telemetry")
def get_telemetry() -> Dict[str, Any]:
    return service.get_telemetry()


@router.get("/habitats")
def list_habitats() -> List[Dict[str, Any]]:
    return service.list_habitats()


@router.post("/cycle-atmosphere")
def cycle_atmosphere(payload: CycleAtmosphereRequest) -> Dict[str, Any]:
    return service.cycle_atmosphere(
        habitat_id=payload.habitat_id or "oneill-habitat-alpha-01",
        target_humidity_pct=payload.target_humidity_pct if payload.target_humidity_pct is not None else 50.0,
    )
