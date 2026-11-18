from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional
from app.services.security.quantum_entangled_clock_network import QuantumEntangledClockService

router = APIRouter(prefix="/api/security/quantum-entangled-clock", tags=["Quantum Entangled Clock"])
service = QuantumEntangledClockService()


class SynchronizeMeshRequest(BaseModel):
    node_id: Optional[str] = "clock-node-boulder-nist"
    target_geoid_height_mm: Optional[float] = 1.5


@router.get("/posture")
def get_posture():
    return service.get_posture()


@router.get("/nodes")
def get_nodes():
    return service.list_nodes()


@router.post("/synchronize-mesh")
def synchronize_mesh(req: SynchronizeMeshRequest):
    return service.synchronize_mesh(
        node_id=req.node_id or "clock-node-boulder-nist",
        target_geoid_height_mm=req.target_geoid_height_mm if req.target_geoid_height_mm is not None else 1.5,
    )
