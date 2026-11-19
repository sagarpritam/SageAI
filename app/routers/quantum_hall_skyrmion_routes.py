from fastapi import APIRouter
from pydantic import BaseModel
from typing import Dict, Any, List, Optional
from app.services.infrastructure.quantum_hall_skyrmion_backbone import quantum_hall_skyrmion_service

router = APIRouter(prefix="/api/infrastructure/quantum-hall-skyrmion", tags=["Quantum Hall Skyrmion Backbone"])

class PumpPrecessionRequest(BaseModel):
    texture_id: str = "QHSB-TEXTURE-LATTICE-TRIANGULAR"
    pump_frequency_ghz: Optional[float] = 14.25

@router.get("/telemetry")
def get_telemetry() -> Dict[str, Any]:
    return quantum_hall_skyrmion_service.get_telemetry()

@router.get("/textures")
def get_textures() -> List[Dict[str, Any]]:
    return quantum_hall_skyrmion_service.get_textures()

@router.post("/pump-precession")
def pump_precession(req: PumpPrecessionRequest) -> Dict[str, Any]:
    return quantum_hall_skyrmion_service.pump_precession(
        texture_id=req.texture_id,
        pump_frequency_ghz=req.pump_frequency_ghz or 14.25
    )
