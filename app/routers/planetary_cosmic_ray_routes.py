from fastapi import APIRouter
from pydantic import BaseModel

from app.services.planetary_interstellar_cosmic_ray_modulation_supergrid import (
    get_planetary_cosmic_ray_supergrid,
)

router = APIRouter(prefix="/api/planetary-cosmic-ray", tags=["planetary-cosmic-ray"])


class HarvestGcrRequest(BaseModel):
    node_id: str
    rigidity_gv: float


@router.get("/nodes")
def list_nodes():
    return {"nodes": get_planetary_cosmic_ray_supergrid().list_nodes()}


@router.post("/harvest-gcr-power")
def harvest_gcr_power(req: HarvestGcrRequest):
    return get_planetary_cosmic_ray_supergrid().harvest_gcr_power(
        req.node_id, req.rigidity_gv
    )


@router.get("/metrics")
def get_metrics():
    return get_planetary_cosmic_ray_supergrid().get_metrics()
