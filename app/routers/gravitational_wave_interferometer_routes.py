from fastapi import APIRouter
from pydantic import BaseModel
from typing import Dict, Any, List, Optional
from app.services.infrastructure.gravitational_wave_interferometer import gravitational_wave_service

router = APIRouter(prefix="/api/infrastructure/gravitational-wave-interferometer", tags=["Gravitational Wave Interferometer"])

class TunePhaseRequest(BaseModel):
    arm_id: str = "GWIS-ARM-LISA-ALPHA"
    phase_trim_rad: Optional[float] = 0.00005

@router.get("/telemetry")
def get_telemetry() -> Dict[str, Any]:
    return gravitational_wave_service.get_telemetry()

@router.get("/arms")
def get_arms() -> List[Dict[str, Any]]:
    return gravitational_wave_service.get_arms()

@router.post("/tune-phase")
def tune_phase(req: TunePhaseRequest) -> Dict[str, Any]:
    return gravitational_wave_service.tune_phase(
        arm_id=req.arm_id,
        phase_trim_rad=req.phase_trim_rad or 0.00005
    )
