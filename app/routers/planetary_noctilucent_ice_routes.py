from typing import Any, Dict, Optional

from fastapi import APIRouter

from app.services.planetary_mesospheric_noctilucent_ice_capacitor_supergrid import (
    planetary_mesospheric_noctilucent_ice_capacitor_supergrid,
)

router = APIRouter(
    prefix="/api/planetary-noctilucent-ice",
    tags=["Wave 87 - Planetary Noctilucent Ice Supergrid"],
)


@router.get("/capacitors")
def list_capacitors() -> Dict[str, Any]:
    return planetary_mesospheric_noctilucent_ice_capacitor_supergrid.list_capacitors()


@router.post("/harvest-noctilucent-power")
def harvest_noctilucent_power(
    payload: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    return planetary_mesospheric_noctilucent_ice_capacitor_supergrid.harvest_noctilucent_power(
        payload
    )


@router.get("/metrics")
def get_metrics() -> Dict[str, Any]:
    return planetary_mesospheric_noctilucent_ice_capacitor_supergrid.get_metrics()
