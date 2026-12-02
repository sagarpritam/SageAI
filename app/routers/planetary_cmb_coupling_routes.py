from typing import Any, Dict, Optional

from fastapi import APIRouter

from app.services.planetary_geodynamo_core_mantle_coupling_supergrid import (
    planetary_geodynamo_core_mantle_coupling_supergrid,
)

router = APIRouter(
    prefix="/api/planetary-cmb-coupling",
    tags=["Wave 81 - Planetary CMB Coupling Supergrid"],
)


@router.get("/couplers")
def list_couplers() -> Dict[str, Any]:
    return planetary_geodynamo_core_mantle_coupling_supergrid.list_couplers()


@router.post("/harvest-cmb-power")
def harvest_cmb_power(payload: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    return planetary_geodynamo_core_mantle_coupling_supergrid.harvest_cmb_power(payload)


@router.get("/metrics")
def get_metrics() -> Dict[str, Any]:
    return planetary_geodynamo_core_mantle_coupling_supergrid.get_metrics()
