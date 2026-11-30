from fastapi import APIRouter
from pydantic import BaseModel

from app.services.planetary_heliopause_interstellar_pickup_ion_supergrid import (
    get_planetary_heliopause_supergrid,
)

router = APIRouter(prefix="/api/planetary-heliopause", tags=["planetary-heliopause"])


class HarvestPickupRequest(BaseModel):
    node_id: str
    ena_flux_kev: float


@router.get("/nodes")
def list_nodes():
    return {"nodes": get_planetary_heliopause_supergrid().list_nodes()}


@router.post("/harvest-pickup-power")
def harvest_pickup_power(req: HarvestPickupRequest):
    return get_planetary_heliopause_supergrid().harvest_pickup_power(
        req.node_id, req.ena_flux_kev
    )


@router.get("/metrics")
def get_metrics():
    return get_planetary_heliopause_supergrid().get_metrics()
