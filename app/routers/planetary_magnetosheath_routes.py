from fastapi import APIRouter
from pydantic import BaseModel

from app.services.planetary_magnetosheath_turbulence_cascade_supergrid import (
    get_planetary_magnetosheath_supergrid,
)

router = APIRouter(
    prefix="/api/planetary-magnetosheath", tags=["planetary-magnetosheath"]
)


class HarvestCascadeRequest(BaseModel):
    node_id: str
    alfvenic_mach: float


@router.get("/nodes")
def list_nodes():
    return {"nodes": get_planetary_magnetosheath_supergrid().list_nodes()}


@router.post("/harvest-cascade-power")
def harvest_cascade_power(req: HarvestCascadeRequest):
    return get_planetary_magnetosheath_supergrid().harvest_cascade_power(
        req.node_id, req.alfvenic_mach
    )


@router.get("/metrics")
def get_metrics():
    return get_planetary_magnetosheath_supergrid().get_metrics()
