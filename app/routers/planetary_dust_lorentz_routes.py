from fastapi import APIRouter
from pydantic import BaseModel

from app.services.planetary_interstellar_dust_lorentz_coupling_supergrid import (
    get_planetary_dust_lorentz_supergrid,
)

router = APIRouter(
    prefix="/api/planetary-dust-lorentz", tags=["planetary-dust-lorentz"]
)


class HarvestLorentzRequest(BaseModel):
    node_id: str
    charge_to_mass: float


@router.get("/nodes")
def list_nodes():
    return {"nodes": get_planetary_dust_lorentz_supergrid().list_nodes()}


@router.post("/harvest-lorentz-power")
def harvest_lorentz_power(req: HarvestLorentzRequest):
    return get_planetary_dust_lorentz_supergrid().harvest_lorentz_power(
        req.node_id, req.charge_to_mass
    )


@router.get("/metrics")
def get_metrics():
    return get_planetary_dust_lorentz_supergrid().get_metrics()
