from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional
from app.services.infrastructure.orbital_space_elevator_tether import OrbitalSpaceElevatorService

router = APIRouter(prefix="/api/infrastructure/orbital-space-elevator", tags=["Orbital Space Elevator"])
service = OrbitalSpaceElevatorService()


class HoistPayloadRequest(BaseModel):
    climber_id: Optional[str] = "climber-maglev-hyperion-01"
    payload_tons: Optional[float] = 85.0
    destination: Optional[str] = "Geostationary Apex Anchor (35,786 km)"


@router.get("/telemetry")
def get_telemetry():
    return service.get_telemetry()


@router.get("/climbers")
def get_climbers():
    return service.list_climbers()


@router.post("/hoist-payload")
def hoist_payload(req: HoistPayloadRequest):
    return service.hoist_payload(
        climber_id=req.climber_id or "climber-maglev-hyperion-01",
        payload_tons=req.payload_tons if req.payload_tons is not None else 85.0,
        destination=req.destination or "Geostationary Apex Anchor (35,786 km)",
    )
