from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional
from app.services.security.subsea_sonar_grid import subsea_sonar_grid

router = APIRouter(prefix="/api/security/subsea-sonar", tags=["Subsea Sonar Grid"])

class NeutralizeThreatRequest(BaseModel):
    cable_id: Optional[str] = "cable-tat-14-north"
    acoustic_signature: Optional[str] = "UNAUTHORIZED_SUBMERSIBLE_PROXIMITY"

@router.get("/posture")
def get_sonar_posture():
    return subsea_sonar_grid.get_sonar_posture()

@router.get("/cables")
def get_cables():
    return subsea_sonar_grid.get_cables()

@router.post("/neutralize-threat")
def neutralize_threat(payload: NeutralizeThreatRequest):
    return subsea_sonar_grid.neutralize_subsea_threat(
        cable_id=payload.cable_id or "cable-tat-14-north",
        acoustic_signature=payload.acoustic_signature or "UNAUTHORIZED_SUBMERSIBLE_PROXIMITY"
    )
