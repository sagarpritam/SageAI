from typing import Any, Dict, List
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.services.infrastructure.cosmic_string_lens import CosmicStringLensService

router = APIRouter(
    prefix="/api/infrastructure/cosmic-string-lens",
    tags=["Cosmic String Lens (CTO)"],
)

service = CosmicStringLensService()


class MapShearRequest(BaseModel):
    node_id: str = Field(..., description="Target lensing node ID")
    target_quasar: str = Field(..., description="Target background quasar or radio source")
    deflection_arcsec: float = Field(..., gt=0, description="Deflection angle in arcseconds")


@router.get("/telemetry", response_model=Dict[str, Any])
async def get_lens_telemetry() -> Dict[str, Any]:
    try:
        return service.get_lens_telemetry()
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))


@router.get("/nodes", response_model=List[Dict[str, Any]])
async def get_lensing_nodes() -> List[Dict[str, Any]]:
    try:
        return service.get_lensing_nodes()
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))


@router.post("/map-shear", response_model=Dict[str, Any])
async def map_spacetime_shear(req: MapShearRequest) -> Dict[str, Any]:
    try:
        return service.map_spacetime_shear(
            node_id=req.node_id,
            target_quasar=req.target_quasar,
            deflection_arcsec=req.deflection_arcsec,
        )
    except ValueError as val_err:
        raise HTTPException(status_code=400, detail=str(val_err))
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))
