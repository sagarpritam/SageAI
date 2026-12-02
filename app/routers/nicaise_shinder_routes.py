from fastapi import APIRouter
from pydantic import BaseModel

from app.services.nicaise_shinder_motivic_volume_firewall import (
    get_nicaise_shinder_firewall,
)

router = APIRouter(prefix="/api/nicaise-shinder", tags=["nicaise-shinder"])


class EvaluateVolumeRequest(BaseModel):
    degeneration_id: str
    tropical_dim: int = 3


@router.get("/degenerations")
def list_degenerations():
    return {"degenerations": get_nicaise_shinder_firewall().list_degenerations()}


@router.post("/evaluate-volume")
def evaluate_volume(req: EvaluateVolumeRequest):
    return get_nicaise_shinder_firewall().evaluate_volume(
        req.degeneration_id, req.tropical_dim
    )


@router.get("/metrics")
def get_metrics():
    return get_nicaise_shinder_firewall().get_metrics()
