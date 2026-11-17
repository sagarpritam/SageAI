from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional
from app.services.infrastructure.geothermal_datacenter_mesh import geothermal_datacenter_mesh

router = APIRouter(prefix="/api/infrastructure/geothermal-datacenter", tags=["Geothermal Datacenter"])

class ModulateReactorRequest(BaseModel):
    borehole_id: Optional[str] = "borehole-iceland-bh01"
    throttle_pct: Optional[float] = 100.0

@router.get("/telemetry")
def get_reactor_telemetry():
    return geothermal_datacenter_mesh.get_reactor_telemetry()

@router.get("/boreholes")
def get_boreholes():
    return geothermal_datacenter_mesh.get_boreholes()

@router.post("/modulate-reactor")
def modulate_reactor(payload: ModulateReactorRequest):
    return geothermal_datacenter_mesh.modulate_reactor(
        borehole_id=payload.borehole_id or "borehole-iceland-bh01",
        throttle_pct=payload.throttle_pct if payload.throttle_pct is not None else 100.0
    )