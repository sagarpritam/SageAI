"""
FastAPI Router for Option B Wave 46: Sovereign Planetary Superconducting Exciton-Polariton Supergrid.
"""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.services.polariton_bec_supergrid.polariton_bec_supergrid import (
    get_polariton_bec_supergrid,
)

router = APIRouter(
    prefix="/api/polariton-bec-supergrid",
    tags=["Option B Wave 46: Exciton-Polariton Supergrid"],
)


class HarvestPolaritonRequest(BaseModel):
    array_id: str = Field(..., description="ID of the polariton BEC power array")
    condensate_density: float = Field(
        default=4.8e14,
        ge=1.0e13,
        le=1.0e16,
        description="Macroscopic BEC condensate density in cm^-2",
    )
    detuning_mev: float = Field(
        default=0.0,
        ge=-50.0,
        le=50.0,
        description="Microcavity photon-exciton energy detuning in meV",
    )
    pump_power_mw: float = Field(
        default=350.0,
        ge=50.0,
        le=1000.0,
        description="Optical parametric oscillator pump power in mW",
    )


@router.get("/arrays")
async def list_polariton_arrays():
    """List registered exciton-polariton BEC power arrays."""
    sg = get_polariton_bec_supergrid()
    return {"arrays": sg.get_arrays()}


@router.post("/harvest-polariton")
async def harvest_polariton_route(request: HarvestPolaritonRequest):
    """Harvest non-equilibrium exciton-polariton BEC power with zero carbon/waste."""
    sg = get_polariton_bec_supergrid()
    try:
        return sg.harvest_polariton_power(
            array_id=request.array_id,
            condensate_density=request.condensate_density,
            detuning_mev=request.detuning_mev,
            pump_power_mw=request.pump_power_mw,
        )
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.get("/metrics")
async def get_supergrid_metrics_route():
    """Return aggregate Exciton-Polariton Supergrid telemetry."""
    sg = get_polariton_bec_supergrid()
    return sg.get_supergrid_metrics()

