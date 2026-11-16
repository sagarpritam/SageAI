"""
FastAPI Router for Option B Wave 47: Sovereign Planetary Superconducting Topological Superconductor Majorana Zero Mode Power Grid.
"""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.services.majorana_supergrid_power.majorana_supergrid_power import (
    get_majorana_supergrid_power,
)

router = APIRouter(
    prefix="/api/majorana-supergrid-power",
    tags=["Option B Wave 47: Majorana Zero Mode Power Grid"],
)


class HarvestMajoranaRequest(BaseModel):
    array_id: str = Field(..., description="ID of the Majorana superconductor nanowire array")
    zeeman_field_tesla: float = Field(1.25, ge=0.1, le=10.0, description="Applied perpendicular Zeeman magnetic field in Tesla")
    chemical_potential_mu_mev: float = Field(0.5, ge=0.0, le=5.0, description="Semiconductor chemical potential in meV")
    supercurrent_bias_ma: float = Field(4.2, ge=0.1, le=50.0, description="Supercurrent bias in mA")
    grid_gain: float = Field(1.0, ge=0.1, le=10.0, description="Planetary grid amplification gain")


@router.get("/arrays")
async def list_arrays():
    """List registered Majorana zero mode power grid arrays."""
    svc = get_majorana_supergrid_power()
    return {"arrays": svc.get_arrays()}


@router.post("/harvest-majorana")
async def harvest_majorana_route(request: HarvestMajoranaRequest):
    """Harvest clean planetary supergrid power via topological Majorana zero modes."""
    svc = get_majorana_supergrid_power()
    try:
        return svc.harvest_majorana(
            array_id=request.array_id,
            zeeman_field_tesla=request.zeeman_field_tesla,
            chemical_potential_mu_mev=request.chemical_potential_mu_mev,
            supercurrent_bias_ma=request.supercurrent_bias_ma,
            grid_gain=request.grid_gain,
        )
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.get("/metrics")
async def get_majorana_metrics():
    """Return aggregate telemetry on the planetary Majorana supergrid."""
    svc = get_majorana_supergrid_power()
    return svc.get_metrics()

