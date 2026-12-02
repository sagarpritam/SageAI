from typing import Any, Dict, Optional

from fastapi import APIRouter

from app.services.planetary_magnetotelluric_telluric_current_supergrid import (
    planetary_magnetotelluric_telluric_current_supergrid,
)

router = APIRouter(
    prefix="/api/planetary-telluric", tags=["Wave 80 - Planetary Telluric Supergrid"]
)


@router.get("/grids")
def list_grids() -> Dict[str, Any]:
    return planetary_magnetotelluric_telluric_current_supergrid.list_grids()


@router.post("/harvest-telluric-power")
def harvest_telluric_power(payload: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    return planetary_magnetotelluric_telluric_current_supergrid.harvest_telluric_power(
        payload
    )


@router.get("/metrics")
def get_metrics() -> Dict[str, Any]:
    return planetary_magnetotelluric_telluric_current_supergrid.get_metrics()
