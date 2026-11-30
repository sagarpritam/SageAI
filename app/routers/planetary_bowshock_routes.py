from fastapi import APIRouter
from pydantic import BaseModel

from app.services.planetary_bow_shock_fermi_acceleration_supergrid import (
    get_planetary_bowshock_supergrid,
)

router = APIRouter(prefix="/api/planetary-bowshock", tags=["planetary-bowshock"])


class HarvestFermiRequest(BaseModel):
    node_id: str
    compression_ratio: float


@router.get("/nodes")
def list_nodes():
    return {"nodes": get_planetary_bowshock_supergrid().list_nodes()}


@router.post("/harvest-fermi-power")
def harvest_fermi_power(req: HarvestFermiRequest):
    return get_planetary_bowshock_supergrid().harvest_fermi_power(
        req.node_id, req.compression_ratio
    )


@router.get("/metrics")
def get_metrics():
    return get_planetary_bowshock_supergrid().get_metrics()
