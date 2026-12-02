from fastapi import APIRouter
from pydantic import BaseModel

from app.services.planetary_interstellar_oort_cloud_gravitational_lensing_supergrid import (
    get_planetary_oort_lens_supergrid,
)

router = APIRouter(prefix="/api/planetary-oort-lens", tags=["planetary-oort-lens"])


class HarvestSglRequest(BaseModel):
    node_id: str
    focal_au: float


@router.get("/nodes")
def list_nodes():
    return {"nodes": get_planetary_oort_lens_supergrid().list_nodes()}


@router.post("/harvest-sgl-power")
def harvest_sgl_power(req: HarvestSglRequest):
    return get_planetary_oort_lens_supergrid().harvest_sgl_power(
        req.node_id, req.focal_au
    )


@router.get("/metrics")
def get_metrics():
    return get_planetary_oort_lens_supergrid().get_metrics()
