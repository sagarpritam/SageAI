from typing import Any, Dict, List, Optional
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.services.security.quantum_cryptanalytic_sandbox import QuantumCryptanalyticSandboxService

router = APIRouter(prefix="/api/security/quantum-cryptanalytic", tags=["Quantum Cryptanalysis"])
service = QuantumCryptanalyticSandboxService()


class ReratchetKeysRequest(BaseModel):
    algorithm_id: str = Field(..., description="Post-quantum cryptographic algorithm ID")
    entropy_seed: Optional[str] = Field(
        "0x4f8a12c9b63d7e108529aa", description="Quantum-safe entropy seed for live key rotation"
    )


@router.get("/posture")
def get_quantum_cryptanalytic_posture() -> Dict[str, Any]:
    try:
        return service.get_posture()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/algorithms")
def list_pqc_algorithms() -> List[Dict[str, Any]]:
    try:
        return service.list_algorithms()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/re-ratchet")
def reratchet_pqc_keys(req: ReratchetKeysRequest) -> Dict[str, Any]:
    try:
        return service.reratchet_keys(
            algorithm_id=req.algorithm_id,
            entropy_seed=req.entropy_seed or "0x4f8a12c9b63d7e108529aa",
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
