from typing import Any, Dict, Optional

from fastapi import APIRouter

from app.services.planetary_tropospheric_jetstream_kite_supergrid import (
    planetary_tropospheric_jetstream_kite_supergrid,
)

router = APIRouter(
    prefix="/api/planetary-jetstream-kite",
    tags=["Wave 86 - Planetary Jetstream Kite Supergrid"],
)


@router.get("/kites")
def list_kites() -> Dict[str, Any]:
    return planetary_tropospheric_jetstream_kite_supergrid.list_kites()


@router.post("/harvest-jetstream-kite-power")
def harvest_jetstream_kite_power(
    payload: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    return planetary_tropospheric_jetstream_kite_supergrid.harvest_jetstream_kite_power(
        payload
    )


@router.get("/metrics")
def get_metrics() -> Dict[str, Any]:
    return planetary_tropospheric_jetstream_kite_supergrid.get_metrics()
