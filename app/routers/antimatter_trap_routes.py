from typing import Any, Dict, List, Optional
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.services.infrastructure.antimatter_trap_turbine import AntimatterTrapTurbineService

router = APIRouter(prefix="/api/infrastructure/antimatter-trap", tags=["Antimatter Trap"])
service = AntimatterTrapTurbineService()


class PulseTurbineRequest(BaseModel):
    trap_id: str = Field(..., description="Penning trap unit identifier")
    positron_annihilation_count: Optional[float] = Field(
        1500000000.0, description="Number of positrons released for catalyzed micro-fusion"
    )


@router.get("/telemetry")
def get_antimatter_telemetry() -> Dict[str, Any]:
    try:
        return service.get_telemetry()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/traps")
def list_antimatter_traps() -> List[Dict[str, Any]]:
    try:
        return service.list_traps()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/pulse-turbine")
def pulse_antimatter_microfusion(req: PulseTurbineRequest) -> Dict[str, Any]:
    try:
        return service.pulse_turbine(
            trap_id=req.trap_id,
            positron_annihilation_count=req.positron_annihilation_count or 1500000000.0,
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
