from typing import Any, Dict, Optional

from fastapi import APIRouter

from app.services.planetary_thermohaline_abyssal_salinity_supergrid import (
    planetary_thermohaline_abyssal_salinity_supergrid,
)

router = APIRouter(
    prefix="/api/planetary-abyssal-salinity",
    tags=["Wave 84 - Planetary Abyssal Salinity Supergrid"],
)


@router.get("/cells")
def list_cells() -> Dict[str, Any]:
    return planetary_thermohaline_abyssal_salinity_supergrid.list_cells()


@router.post("/harvest-abyssal-salinity-power")
def harvest_abyssal_salinity_power(
    payload: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    return planetary_thermohaline_abyssal_salinity_supergrid.harvest_abyssal_salinity_power(
        payload
    )


@router.get("/metrics")
def get_metrics() -> Dict[str, Any]:
    return planetary_thermohaline_abyssal_salinity_supergrid.get_metrics()
