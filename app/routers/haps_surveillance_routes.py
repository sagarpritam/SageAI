from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional
from app.services.security.haps_surveillance_dome import haps_surveillance_dome

router = APIRouter(prefix="/api/security/haps-surveillance", tags=["HAPS Surveillance Dome"])

class TaskOrbitRequest(BaseModel):
    platform_id: Optional[str] = "haps-station-alpha-va"
    target_corridor: Optional[str] = "Ashburn Hyperscale East Coast Corridor"

@router.get("/posture")
def get_dome_posture():
    return haps_surveillance_dome.get_dome_posture()

@router.get("/platforms")
def get_platforms():
    return haps_surveillance_dome.get_platforms()

@router.post("/task-orbit")
def task_orbit(payload: TaskOrbitRequest):
    return haps_surveillance_dome.task_haps_orbit(
        platform_id=payload.platform_id or "haps-station-alpha-va",
        target_corridor=payload.target_corridor or "Ashburn Hyperscale East Coast Corridor"
    )
