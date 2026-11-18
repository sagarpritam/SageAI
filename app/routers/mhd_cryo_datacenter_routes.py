from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional
from app.services.infrastructure.mhd_cryo_datacenter_mesh import mhd_cryo_datacenter_mesh

router = APIRouter(prefix="/api/infrastructure/mhd-cryo-datacenter", tags=["MHD Cryo Datacenter"])

class ModulatePumpRequest(BaseModel):
    pod_id: Optional[str] = "pod-mhd-abyssal-01"
    target_magnetic_field_tesla: Optional[float] = 8.8

@router.get("/telemetry")
def get_reactor_telemetry():
    return mhd_cryo_datacenter_mesh.get_reactor_telemetry()

@router.get("/pods")
def get_pods():
    return mhd_cryo_datacenter_mesh.get_pods()

@router.post("/modulate-pump")
def modulate_pump(payload: ModulatePumpRequest):
    return mhd_cryo_datacenter_mesh.modulate_mhd_pump(
        pod_id=payload.pod_id or "pod-mhd-abyssal-01",
        target_magnetic_field_tesla=payload.target_magnetic_field_tesla if payload.target_magnetic_field_tesla is not None else 8.8
    )
