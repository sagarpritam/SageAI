from typing import Any, Dict, List
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.services.security.vacuum_decay_sentinel import VacuumDecaySentinelService

router = APIRouter(
    prefix="/api/security/vacuum-decay-sentinel",
    tags=["Vacuum Decay Sentinel (CISO)"],
)

service = VacuumDecaySentinelService()


class QuenchBubbleRequest(BaseModel):
    detector_id: str = Field(..., description="Target bubble detector ID")
    quench_field_intensity_gev: float = Field(..., gt=0, description="Quench field intensity in GeV")


@router.get("/status", response_model=Dict[str, Any])
async def get_sentinel_status() -> Dict[str, Any]:
    try:
        return service.get_sentinel_posture()
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))


@router.get("/detectors", response_model=List[Dict[str, Any]])
async def get_bubble_detectors() -> List[Dict[str, Any]]:
    try:
        return service.get_bubble_detectors()
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))


@router.post("/quench", response_model=Dict[str, Any])
async def quench_bubble_nucleation(req: QuenchBubbleRequest) -> Dict[str, Any]:
    try:
        return service.quench_bubble_nucleation(
            detector_id=req.detector_id,
            quench_field_intensity_gev=req.quench_field_intensity_gev,
        )
    except ValueError as val_err:
        raise HTTPException(status_code=400, detail=str(val_err))
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))
