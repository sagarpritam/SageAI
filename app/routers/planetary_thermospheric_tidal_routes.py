from typing import Any, Dict, Optional

from fastapi import APIRouter

from app.services.planetary_thermospheric_tidal_dynamo_supergrid import (
    planetary_thermospheric_tidal_dynamo_supergrid,
)

router = APIRouter(
    prefix="/api/planetary-thermospheric-tidal",
    tags=["Wave 88 - Planetary Thermospheric Tidal Supergrid"],
)


@router.get("/dynamos")
def list_dynamos() -> Dict[str, Any]:
    return planetary_thermospheric_tidal_dynamo_supergrid.list_dynamos()


@router.post("/harvest-thermospheric-tidal-power")
def harvest_thermospheric_tidal_power(
    payload: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    return planetary_thermospheric_tidal_dynamo_supergrid.harvest_thermospheric_tidal_power(
        payload
    )


@router.get("/metrics")
def get_metrics() -> Dict[str, Any]:
    return planetary_thermospheric_tidal_dynamo_supergrid.get_metrics()
