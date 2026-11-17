from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional
from app.services.security.quantum_rng_sentinel import quantum_rng_sentinel

router = APIRouter(prefix="/api/security/quantum-rng", tags=["Quantum Hardware RNG"])

class ReseedRequest(BaseModel):
    source_device_id: Optional[str] = "qrng-hw-us-east-1"
    bytes_to_inject: Optional[int] = 268435456

@router.get("/entropy")
def get_entropy_posture():
    return quantum_rng_sentinel.get_entropy_posture()

@router.get("/devices")
def get_hardware_devices():
    return quantum_rng_sentinel.get_hardware_devices()

@router.post("/reseed-pool")
def reseed_entropy_pool(payload: ReseedRequest):
    return quantum_rng_sentinel.reseed_entropy_pool(
        source_device_id=payload.source_device_id or "qrng-hw-us-east-1",
        bytes_to_inject=payload.bytes_to_inject or 268435456
    )
