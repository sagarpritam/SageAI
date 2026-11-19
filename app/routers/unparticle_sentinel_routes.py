from fastapi import APIRouter
from pydantic import BaseModel
from typing import Dict, Any, List
from app.services.security.unparticle_sentinel import unparticle_sentinel_service

router = APIRouter(prefix="/api/security/unparticle-sentinel", tags=["Unparticle Sentinel"])

class QuenchLeakageRequest(BaseModel):
    sector_id: str
    quench_intensity_gev: float = 0.05

@router.get("/posture")
async def get_posture() -> Dict[str, Any]:
    return unparticle_sentinel_service.get_security_posture()

@router.get("/sectors")
async def list_sectors() -> List[Dict[str, Any]]:
    return unparticle_sentinel_service.list_sectors()

@router.post("/quench")
async def quench_leakage(req: QuenchLeakageRequest) -> Dict[str, Any]:
    return unparticle_sentinel_service.quench_unparticle_leakage(
        sector_id=req.sector_id,
        quench_intensity_gev=req.quench_intensity_gev
    )
