from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional
from app.services.infrastructure.datacenter_thermal_governor import datacenter_thermal_governor

router = APIRouter(prefix="/api/infrastructure/datacenter-thermal", tags=["Datacenter Thermal Governor"])

class CoolingOptimizeRequest(BaseModel):
    pod_id: Optional[str] = "pod-04-alpine-hydro"
    flow_boost_pct: Optional[int] = 15

@router.get("/telemetry")
def get_thermal_telemetry():
    return datacenter_thermal_governor.get_thermal_telemetry()

@router.get("/pods")
def get_immersion_pods():
    return datacenter_thermal_governor.get_immersion_pods()

@router.post("/optimize-cooling")
def optimize_cooling(payload: CoolingOptimizeRequest):
    return datacenter_thermal_governor.optimize_cooling_loop(
        pod_id=payload.pod_id or "pod-04-alpine-hydro",
        flow_boost_pct=payload.flow_boost_pct or 15
    )
