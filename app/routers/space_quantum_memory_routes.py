from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional
from app.services.security.space_quantum_memory_array import SpaceQuantumMemoryService

router = APIRouter(prefix="/api/security/space-quantum-memory", tags=["Space Quantum Memory"])
service = SpaceQuantumMemoryService()


class BufferKeysRequest(BaseModel):
    node_id: Optional[str] = "sqm-node-leo-alpha"
    key_bits: Optional[int] = 4096


@router.get("/posture")
def get_posture():
    return service.get_posture()


@router.get("/nodes")
def get_nodes():
    return service.list_nodes()


@router.post("/buffer-keys")
def buffer_keys(req: BufferKeysRequest):
    return service.buffer_quantum_keys(
        node_id=req.node_id or "sqm-node-leo-alpha",
        key_bits=req.key_bits or 4096,
    )
