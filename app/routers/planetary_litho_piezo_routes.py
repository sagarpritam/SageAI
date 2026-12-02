from typing import Any, Dict, Optional

from fastapi import APIRouter

from app.services.planetary_lithospheric_piezo_tectonic_supergrid import (
    planetary_lithospheric_piezo_tectonic_supergrid,
)

router = APIRouter(
    prefix="/api/planetary-litho-piezo",
    tags=["Wave 83 - Planetary Litho Piezo Supergrid"],
)


@router.get("/arrays")
def list_arrays() -> Dict[str, Any]:
    return planetary_lithospheric_piezo_tectonic_supergrid.list_arrays()


@router.post("/harvest-litho-piezo-power")
def harvest_litho_piezo_power(
    payload: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    return planetary_lithospheric_piezo_tectonic_supergrid.harvest_litho_piezo_power(
        payload
    )


@router.get("/metrics")
def get_metrics() -> Dict[str, Any]:
    return planetary_lithospheric_piezo_tectonic_supergrid.get_metrics()
