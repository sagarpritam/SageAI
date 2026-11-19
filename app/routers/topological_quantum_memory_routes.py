from typing import Optional
from fastapi import APIRouter
from pydantic import BaseModel

from app.services.infrastructure.topological_quantum_memory import TopologicalQuantumMemoryService

router = APIRouter(prefix="/api/infrastructure/topological-quantum-memory", tags=["topological-quantum-memory"])
service = TopologicalQuantumMemoryService()


class BraidQubitsRequest(BaseModel):
    bank_id: str
    qubits_to_braid: Optional[int] = 500000
    braid_sequence: Optional[str] = "SIGMA_1_SIGMA_2_INV_FIBONACCI"


@router.get("/telemetry")
def get_telemetry():
    return service.get_telemetry()


@router.get("/banks")
def list_banks():
    return service.list_banks()


@router.post("/braid")
def braid_qubits(req: BraidQubitsRequest):
    return service.braid_qubits(
        bank_id=req.bank_id,
        qubits_to_braid=req.qubits_to_braid or 500000,
        braid_sequence=req.braid_sequence or "SIGMA_1_SIGMA_2_INV_FIBONACCI",
    )
