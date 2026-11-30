from fastapi import APIRouter
from pydantic import BaseModel

from app.services.planetary_solar_wind_alfven_icme_supergrid import (
    get_planetary_icme_supergrid,
)

router = APIRouter(prefix="/api/planetary-icme", tags=["planetary-icme"])


class HarvestIcmeRequest(BaseModel):
    node_id: str
    bz_nt: float


@router.get("/nodes")
def list_nodes():
    return {"nodes": get_planetary_icme_supergrid().list_nodes()}


@router.post("/harvest-icme-power")
def harvest_icme_power(req: HarvestIcmeRequest):
    return get_planetary_icme_supergrid().harvest_icme_power(req.node_id, req.bz_nt)


@router.get("/metrics")
def get_metrics():
    return get_planetary_icme_supergrid().get_metrics()
