from typing import Any, Dict, List
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.services.infrastructure.stellar_crucible import StellarCrucibleService

router = APIRouter(
    prefix="/api/infrastructure/stellar-crucible",
    tags=["Stellar Nursery Crucible (CTO)"],
)

service = StellarCrucibleService()


class StellarIgnitionRequest(BaseModel):
    core_id: str = Field(..., description="Target protostellar core ID")
    deuterium_feed_rate_kg_sec: float = Field(..., gt=0, description="Deuterium injection rate in kg/sec")
    confinement_field_tesla: float = Field(..., gt=0, description="Magnetic pinch confinement field in Tesla")


@router.get("/telemetry", response_model=Dict[str, Any])
async def get_crucible_telemetry() -> Dict[str, Any]:
    try:
        return service.get_crucible_telemetry()
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))


@router.get("/cores", response_model=List[Dict[str, Any]])
async def get_protostellar_cores() -> List[Dict[str, Any]]:
    try:
        return service.get_protostellar_cores()
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))


@router.post("/ignite", response_model=Dict[str, Any])
async def trigger_stellar_ignition(req: StellarIgnitionRequest) -> Dict[str, Any]:
    try:
        return service.trigger_stellar_ignition(
            core_id=req.core_id,
            deuterium_feed_rate_kg_sec=req.deuterium_feed_rate_kg_sec,
            confinement_field_tesla=req.confinement_field_tesla,
        )
    except ValueError as val_err:
        raise HTTPException(status_code=400, detail=str(val_err))
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))
