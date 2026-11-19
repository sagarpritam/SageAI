from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional
from app.services.infrastructure.ryu_takayanagi_backbone import ryu_takayanagi_service

router = APIRouter(prefix="/api/infrastructure/ryu-takayanagi", tags=["Ryu-Takayanagi Backbone"])

class BulkReconstructionRequest(BaseModel):
    channel_id: str = "RT-MINIMAL-SURFACE-ALPHA"
    subregion_size_l: Optional[float] = 12.5

@router.get("/telemetry")
def get_ryu_takayanagi_telemetry():
    return ryu_takayanagi_service.get_telemetry()

@router.get("/channels")
def get_ryu_takayanagi_channels():
    return ryu_takayanagi_service.list_channels()

@router.post("/reconstruct-bulk")
def reconstruct_bulk(req: BulkReconstructionRequest):
    return ryu_takayanagi_service.reconstruct_bulk(
        channel_id=req.channel_id,
        subregion_size_l=req.subregion_size_l or 12.5
    )
