from typing import Any, Dict, List
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.services.security.tachyonic_causal_perimeter import TachyonicCausalPerimeterService

router = APIRouter(
    prefix="/api/security/tachyonic-causal-perimeter",
    tags=["Tachyonic Causal Perimeter (CISO)"],
)

service = TachyonicCausalPerimeterService()


class SuppressAnomalyRequest(BaseModel):
    array_id: str = Field(..., description="Target detector array ID")
    anomaly_type: str = Field(..., description="Classification of causal chronoclasm anomaly")
    dampening_energy_terajoules: float = Field(..., gt=0, description="Dampening energy in terajoules")


@router.get("/status", response_model=Dict[str, Any])
async def get_perimeter_status() -> Dict[str, Any]:
    try:
        return service.get_perimeter_posture()
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))


@router.get("/detectors", response_model=List[Dict[str, Any]])
async def get_detector_arrays() -> List[Dict[str, Any]]:
    try:
        return service.get_detector_arrays()
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))


@router.post("/suppress-anomaly", response_model=Dict[str, Any])
async def suppress_causal_anomaly(req: SuppressAnomalyRequest) -> Dict[str, Any]:
    try:
        return service.suppress_causal_anomaly(
            array_id=req.array_id,
            anomaly_type=req.anomaly_type,
            dampening_energy_terajoules=req.dampening_energy_terajoules,
        )
    except ValueError as val_err:
        raise HTTPException(status_code=400, detail=str(val_err))
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))
