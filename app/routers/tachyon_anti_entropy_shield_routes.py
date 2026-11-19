from typing import Optional
from fastapi import APIRouter
from pydantic import BaseModel

from app.services.security.tachyon_anti_entropy_shield import TachyonAntiEntropyShieldService

router = APIRouter(prefix="/api/security/tachyon-anti-entropy-shield", tags=["tachyon-anti-entropy-shield"])
service = TachyonAntiEntropyShieldService()


class QuenchEntropyRequest(BaseModel):
    sector_id: str
    quench_mode: Optional[str] = "NON_HERMITIAN_PT_SYMMETRIC"
    delta_entropy_j_k: Optional[float] = -1.25e24


@router.get("/status")
def get_status():
    return service.get_status()


@router.get("/sectors")
def list_sectors():
    return service.list_sectors()


@router.post("/quench")
def quench_entropy(req: QuenchEntropyRequest):
    return service.quench_entropy(
        sector_id=req.sector_id,
        quench_mode=req.quench_mode or "NON_HERMITIAN_PT_SYMMETRIC",
        delta_entropy_j_k=req.delta_entropy_j_k or -1.25e24,
    )
