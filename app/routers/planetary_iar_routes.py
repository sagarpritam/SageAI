from typing import Any, Dict, Optional

from fastapi import APIRouter

from app.services.planetary_ionospheric_alfven_resonator_supergrid import (
    planetary_ionospheric_alfven_resonator_supergrid,
)

router = APIRouter(
    prefix="/api/planetary-iar", tags=["Wave 79 - Planetary IAR Supergrid"]
)


@router.get("/resonators")
def list_resonators() -> Dict[str, Any]:
    return planetary_ionospheric_alfven_resonator_supergrid.list_resonators()


@router.post("/harvest-iar-power")
def harvest_iar_power(payload: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    return planetary_ionospheric_alfven_resonator_supergrid.harvest_iar_power(payload)


@router.get("/metrics")
def get_metrics() -> Dict[str, Any]:
    return planetary_ionospheric_alfven_resonator_supergrid.get_metrics()
