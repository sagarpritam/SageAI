from typing import Any, Dict, List, Optional
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.services.infrastructure.stellarator_hypergrid_mesh import StellaratorHypergridService

router = APIRouter(prefix="/api/infrastructure/stellarator-hypergrid", tags=["Stellarator Hypergrid"])
service = StellaratorHypergridService()


class ModulateStellaratorRequest(BaseModel):
    coil_id: str = Field(..., description="Modular 3D twist coil ID")
    shear_correction_pct: Optional[float] = Field(
        2.4, description="Magnetic rotational transform shear modulation in percent"
    )


@router.get("/telemetry")
def get_stellarator_telemetry() -> Dict[str, Any]:
    try:
        return service.get_telemetry()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/coils")
def list_modular_coils() -> List[Dict[str, Any]]:
    try:
        return service.list_coils()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/modulate-stellarator")
def modulate_stellarator_magnetic_field(req: ModulateStellaratorRequest) -> Dict[str, Any]:
    try:
        return service.modulate_stellarator(
            coil_id=req.coil_id,
            shear_correction_pct=req.shear_correction_pct or 2.4,
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
