from fastapi import APIRouter
from pydantic import BaseModel

from app.services.planetary_interstellar_lyman_alpha_heliotail_supergrid import (
    get_planetary_heliotail_supergrid,
)

router = APIRouter(prefix="/api/planetary-heliotail", tags=["planetary-heliotail"])


class HarvestHeliotailRequest(BaseModel):
    node_id: str
    lyman_rayleighs: float


@router.get("/nodes")
def list_nodes():
    return {"nodes": get_planetary_heliotail_supergrid().list_nodes()}


@router.post("/harvest-heliotail-power")
def harvest_heliotail_power(req: HarvestHeliotailRequest):
    return get_planetary_heliotail_supergrid().harvest_heliotail_power(
        req.node_id, req.lyman_rayleighs
    )


@router.get("/metrics")
def get_metrics():
    return get_planetary_heliotail_supergrid().get_metrics()
