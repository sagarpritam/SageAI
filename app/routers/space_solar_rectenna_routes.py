from typing import Any, Dict, List, Optional
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.services.infrastructure.space_solar_rectenna_grid import SpaceSolarRectennaGridService

router = APIRouter(prefix="/api/infrastructure/space-solar-rectenna", tags=["Space Solar Rectenna"])
service = SpaceSolarRectennaGridService()


class SteerBeamRequest(BaseModel):
    array_id: str = Field(..., description="Target terrestrial rectenna array ID")
    phase_shift_deg: Optional[float] = Field(
        14.8, description="Orbital phased-array microwave beam steering angle in degrees"
    )


@router.get("/telemetry")
def get_space_solar_telemetry() -> Dict[str, Any]:
    try:
        return service.get_telemetry()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/arrays")
def list_rectenna_arrays() -> List[Dict[str, Any]]:
    try:
        return service.list_arrays()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/steer-beam")
def steer_microwave_beam(req: SteerBeamRequest) -> Dict[str, Any]:
    try:
        return service.steer_beam(
            array_id=req.array_id,
            phase_shift_deg=req.phase_shift_deg or 14.8,
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
