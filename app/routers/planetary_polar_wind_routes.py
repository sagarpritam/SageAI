from typing import Any, Dict, Optional

from fastapi import APIRouter

from app.services.planetary_polar_wind_outflow_supergrid import (
    planetary_polar_wind_outflow_supergrid,
)

router = APIRouter(
    prefix="/api/planetary-polar-wind",
    tags=["Wave 78 - Planetary Polar Wind Supergrid"],
)


@router.get("/arrays")
def list_arrays() -> Dict[str, Any]:
    return planetary_polar_wind_outflow_supergrid.list_arrays()


@router.post("/harvest-polar-wind-power")
def harvest_polar_wind_power(
    payload: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    return planetary_polar_wind_outflow_supergrid.harvest_polar_wind_power(payload)


@router.get("/metrics")
def get_metrics() -> Dict[str, Any]:
    return planetary_polar_wind_outflow_supergrid.get_metrics()
