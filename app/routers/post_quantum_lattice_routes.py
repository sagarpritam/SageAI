"""
FastAPI Routes for Autonomous Post-Quantum Lattice Key Exchange Module (ML-KEM / ML-DSA).
"""

from fastapi import APIRouter
from pydantic import BaseModel
from app.services.security.post_quantum_lattice import pqc_lattice_engine

router = APIRouter(prefix="/api/security/pqc-lattice", tags=["Post-Quantum Lattice Cryptography"])


class RotateKeyRequest(BaseModel):
    pop_id: str = "POP-US-EAST"


@router.get("/pops")
async def list_pqc_pops():
    """List edge POPs with ML-KEM/ML-DSA lattice key exchange configurations."""
    return pqc_lattice_engine.list_pops()


@router.get("/metrics")
async def get_pqc_metrics():
    """Get global post-quantum cryptographic posture, HNDL risk score, and NTT benchmarks."""
    return pqc_lattice_engine.get_metrics()


@router.post("/rotate")
async def rotate_pqc_key(payload: RotateKeyRequest):
    """Trigger autonomous rotation of post-quantum lattice public key and encapsulation token."""
    return pqc_lattice_engine.rotate_key(pop_id=payload.pop_id)
