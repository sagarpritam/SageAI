from typing import Any, Dict, Optional

from fastapi import APIRouter

from app.services.planetary_geothermal_supercritical_brine_supergrid import (
    planetary_geothermal_supercritical_brine_supergrid,
)

router = APIRouter(
    prefix="/api/planetary-supercritical-brine",
    tags=["Wave 85 - Planetary Supercritical Brine Supergrid"],
)


@router.get("/wells")
def list_wells() -> Dict[str, Any]:
    return planetary_geothermal_supercritical_brine_supergrid.list_wells()


@router.post("/harvest-supercritical-brine-power")
def harvest_supercritical_brine_power(
    payload: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    return planetary_geothermal_supercritical_brine_supergrid.harvest_supercritical_brine_power(
        payload
    )


@router.get("/metrics")
def get_metrics() -> Dict[str, Any]:
    return planetary_geothermal_supercritical_brine_supergrid.get_metrics()
