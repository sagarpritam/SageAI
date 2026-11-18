from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional
from app.services.infrastructure.geothermal_supercritical_tap import GeothermalSupercriticalService

router = APIRouter(prefix="/api/infrastructure/geothermal-supercritical", tags=["Geothermal Supercritical"])
service = GeothermalSupercriticalService()


class ModulateTurbineRequest(BaseModel):
    well_id: Optional[str] = "well-reykjanes-deep-01"
    flow_rate_kg_s: Optional[float] = 65.0


@router.get("/telemetry")
def get_telemetry():
    return service.get_telemetry()


@router.get("/wells")
def get_wells():
    return service.list_wells()


@router.post("/modulate-turbine")
def modulate_turbine(req: ModulateTurbineRequest):
    return service.modulate_turbine(
        well_id=req.well_id or "well-reykjanes-deep-01",
        flow_rate_kg_s=req.flow_rate_kg_s if req.flow_rate_kg_s is not None else 65.0,
    )
