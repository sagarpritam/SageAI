from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional
from app.services.infrastructure.orbital_datacenter_mesh import orbital_datacenter_mesh

router = APIRouter(prefix="/api/infrastructure/orbital-datacenter", tags=["Orbital Datacenter Mesh"])

class DispatchJobRequest(BaseModel):
    node_id: Optional[str] = "sat-compute-sspo-01"
    workload: Optional[str] = "Real-Time Hyperspectral Earth Observation Inference"

@router.get("/telemetry")
def get_mesh_telemetry():
    return orbital_datacenter_mesh.get_mesh_telemetry()

@router.get("/nodes")
def get_nodes():
    return orbital_datacenter_mesh.get_nodes()

@router.post("/dispatch-job")
def dispatch_inference_job(payload: DispatchJobRequest):
    return orbital_datacenter_mesh.dispatch_inference_job(
        node_id=payload.node_id or "sat-compute-sspo-01",
        workload=payload.workload or "Real-Time Hyperspectral Earth Observation Inference"
    )
