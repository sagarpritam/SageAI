from fastapi import APIRouter
from pydantic import BaseModel
from typing import Dict, Any, List
from app.services.infrastructure.axion_string_backbone import axion_string_backbone_service

router = APIRouter(prefix="/api/infrastructure/axion-string-backbone", tags=["Axion String Backbone"])

class ResonateWallRequest(BaseModel):
    resonator_id: str
    frequency_ghz: float = 260.0

@router.get("/telemetry")
async def get_telemetry() -> Dict[str, Any]:
    return axion_string_backbone_service.get_telemetry()

@router.get("/resonators")
async def list_resonators() -> List[Dict[str, Any]]:
    return axion_string_backbone_service.list_resonators()

@router.post("/resonate")
async def resonate_wall(req: ResonateWallRequest) -> Dict[str, Any]:
    return axion_string_backbone_service.resonate_domain_wall(
        resonator_id=req.resonator_id,
        frequency_ghz=req.frequency_ghz
    )
