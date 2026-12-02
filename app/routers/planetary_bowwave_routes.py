from fastapi import APIRouter
from pydantic import BaseModel

from app.services.planetary_interstellar_bow_wave_plasma_supergrid import (
    get_planetary_bowwave_supergrid,
)

router = APIRouter(prefix="/api/planetary-bowwave", tags=["planetary-bowwave"])


class HarvestBowwaveRequest(BaseModel):
    node_id: str
    draping_nt: float


@router.get("/nodes")
def list_nodes():
    return {"nodes": get_planetary_bowwave_supergrid().list_nodes()}


@router.post("/harvest-bowwave-power")
def harvest_bowwave_power(req: HarvestBowwaveRequest):
    return get_planetary_bowwave_supergrid().harvest_bowwave_power(
        req.node_id, req.draping_nt
    )


@router.get("/metrics")
def get_metrics():
    return get_planetary_bowwave_supergrid().get_metrics()
