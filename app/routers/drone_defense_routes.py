from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional
from app.services.security.drone_defense_grid import drone_defense_grid

router = APIRouter(prefix="/api/security/drone-defense", tags=["Drone Defense Grid"])

class NeutralizeTargetRequest(BaseModel):
    perimeter_id: Optional[str] = "perim-ashburn-core"

@router.get("/posture")
def get_defense_posture():
    return drone_defense_grid.get_defense_posture()

@router.get("/perimeters")
def get_perimeters():
    return drone_defense_grid.get_perimeters()

@router.post("/neutralize-target")
def neutralize_target(payload: NeutralizeTargetRequest):
    return drone_defense_grid.neutralize_drone_target(
        perimeter_id=payload.perimeter_id or "perim-ashburn-core"
    )