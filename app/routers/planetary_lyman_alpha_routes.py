from typing import Any, Dict, Optional

from fastapi import APIRouter

from app.services.planetary_exospheric_lyman_alpha_supergrid import (
    planetary_exospheric_lyman_alpha_supergrid,
)

router = APIRouter(
    prefix="/api/planetary-lyman-alpha",
    tags=["Wave 89 - Planetary Lyman-Alpha Supergrid"],
)


@router.get("/collectors")
def list_collectors() -> Dict[str, Any]:
    return planetary_exospheric_lyman_alpha_supergrid.list_collectors()


@router.post("/harvest-lyman-alpha-power")
def harvest_lyman_alpha_power(
    payload: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    return planetary_exospheric_lyman_alpha_supergrid.harvest_lyman_alpha_power(payload)


@router.get("/metrics")
def get_metrics() -> Dict[str, Any]:
    return planetary_exospheric_lyman_alpha_supergrid.get_metrics()
