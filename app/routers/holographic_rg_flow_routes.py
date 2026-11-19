from fastapi import APIRouter
from pydantic import BaseModel
from typing import Dict, Any, List
from app.services.infrastructure.holographic_rg_flow import holographic_rg_flow_service

router = APIRouter(prefix="/api/infrastructure/holographic-rg-flow", tags=["Holographic RG Flow"])

class StabilizeFlowRequest(BaseModel):
    slice_id: str
    target_warp_factor: float = 1.0

@router.get("/telemetry")
async def get_telemetry() -> Dict[str, Any]:
    return holographic_rg_flow_service.get_telemetry()

@router.get("/slices")
async def list_slices() -> List[Dict[str, Any]]:
    return holographic_rg_flow_service.list_radial_slices()

@router.post("/stabilize")
async def stabilize_flow(req: StabilizeFlowRequest) -> Dict[str, Any]:
    return holographic_rg_flow_service.stabilize_radial_flow(
        slice_id=req.slice_id,
        target_warp_factor=req.target_warp_factor
    )
