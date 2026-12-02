from typing import Any, Dict, Optional

from fastapi import APIRouter

from app.services.planetary_inner_core_differential_superrotation_supergrid import (
    planetary_inner_core_differential_superrotation_supergrid,
)

router = APIRouter(
    prefix="/api/planetary-inner-core-rot",
    tags=["Wave 82 - Planetary Inner Core Superrotation"],
)


@router.get("/rotors")
def list_rotors() -> Dict[str, Any]:
    return planetary_inner_core_differential_superrotation_supergrid.list_rotors()


@router.post("/harvest-superrotation-power")
def harvest_superrotation_power(
    payload: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    return planetary_inner_core_differential_superrotation_supergrid.harvest_superrotation_power(
        payload
    )


@router.get("/metrics")
def get_metrics() -> Dict[str, Any]:
    return planetary_inner_core_differential_superrotation_supergrid.get_metrics()
