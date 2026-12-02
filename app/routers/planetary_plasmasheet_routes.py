from typing import Any, Dict, Optional

from fastapi import APIRouter

from app.services.planetary_magnetospheric_plasmasheet_reconnection_supergrid import (
    planetary_magnetospheric_plasmasheet_reconnection_supergrid,
)

router = APIRouter(
    prefix="/api/planetary-plasmasheet",
    tags=["Wave 90 - Planetary Plasmasheet Supergrid"],
)


@router.get("/nodes")
def list_nodes() -> Dict[str, Any]:
    return planetary_magnetospheric_plasmasheet_reconnection_supergrid.list_nodes()


@router.post("/harvest-plasmasheet-power")
def harvest_plasmasheet_power(
    payload: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    return planetary_magnetospheric_plasmasheet_reconnection_supergrid.harvest_plasmasheet_power(
        payload
    )


@router.get("/metrics")
def get_metrics() -> Dict[str, Any]:
    return planetary_magnetospheric_plasmasheet_reconnection_supergrid.get_metrics()
