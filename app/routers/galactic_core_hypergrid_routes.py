from typing import Any, Dict, List
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.services.infrastructure.galactic_core_hypergrid import GalacticCoreHypergridService

router = APIRouter(
    prefix="/api/infrastructure/galactic-hypergrid",
    tags=["Galactic Core HyperGrid (CTO)"],
)

service = GalacticCoreHypergridService()


class ModulatePowerRequest(BaseModel):
    node_id: str = Field(..., description="Target HyperGrid subgrid node ID")
    target_arm: str = Field(..., description="Receiving galactic arm trunk conduit")
    modulated_power_exawatts: float = Field(..., gt=0, description="Amount of power to modulate in exawatts")


@router.get("/telemetry", response_model=Dict[str, Any])
async def get_hypergrid_telemetry() -> Dict[str, Any]:
    try:
        return service.get_telemetry()
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))


@router.get("/nodes", response_model=List[Dict[str, Any]])
async def get_subgrid_nodes() -> List[Dict[str, Any]]:
    try:
        return service.get_subgrid_nodes()
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))


@router.post("/modulate-power", response_model=Dict[str, Any])
async def modulate_hypergrid_power(req: ModulatePowerRequest) -> Dict[str, Any]:
    try:
        return service.modulate_power(
            node_id=req.node_id,
            target_arm=req.target_arm,
            modulated_power_exawatts=req.modulated_power_exawatts,
        )
    except ValueError as val_err:
        raise HTTPException(status_code=400, detail=str(val_err))
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))
