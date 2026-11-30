from fastapi import APIRouter
from pydantic import BaseModel

from app.services.planetary_foreshock_whistler_wave_supergrid import (
    get_planetary_foreshock_supergrid,
)

router = APIRouter(prefix="/api/planetary-foreshock", tags=["planetary-foreshock"])


class HarvestWhistlerRequest(BaseModel):
    node_id: str
    frequency_hz: float


@router.get("/nodes")
def list_nodes():
    return {"nodes": get_planetary_foreshock_supergrid().list_nodes()}


@router.post("/harvest-whistler-power")
def harvest_whistler_power(req: HarvestWhistlerRequest):
    return get_planetary_foreshock_supergrid().harvest_whistler_power(
        req.node_id, req.frequency_hz
    )


@router.get("/metrics")
def get_metrics():
    return get_planetary_foreshock_supergrid().get_metrics()
