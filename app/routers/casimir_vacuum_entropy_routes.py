from fastapi import APIRouter
from pydantic import BaseModel, Field
from typing import Dict, Any, List, Optional
from app.services.security.casimir_vacuum_entropy_beacon import CasimirVacuumEntropyService

router = APIRouter(prefix="/api/security/casimir-vacuum-entropy", tags=["Casimir Vacuum Entropy Beacon"])
service = CasimirVacuumEntropyService()


class EntropySampleRequest(BaseModel):
    cavity_id: Optional[str] = Field("casimir-die-zurich-01", description="Casimir microcavity die ID")
    bits: Optional[int] = Field(8192, description="Entropy bits to sample")


@router.get("/posture")
def get_posture() -> Dict[str, Any]:
    return service.get_posture()


@router.get("/cavities")
def list_cavities() -> List[Dict[str, Any]]:
    return service.list_cavities()


@router.post("/sample-entropy")
def sample_entropy(payload: EntropySampleRequest) -> Dict[str, Any]:
    return service.sample_entropy(
        cavity_id=payload.cavity_id or "casimir-die-zurich-01",
        bits=payload.bits if payload.bits is not None else 8192,
    )
