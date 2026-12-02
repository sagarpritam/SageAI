from typing import Any, Dict, Optional

from fastapi import APIRouter

from app.services.chen_donaldson_sun_kahler_shield import (
    chen_donaldson_sun_kahler_shield,
)

router = APIRouter(
    prefix="/api/chen-donaldson-sun", tags=["Wave 87 - Chen-Donaldson-Sun KE"]
)


@router.get("/ke-metrics")
def list_ke_metrics() -> Dict[str, Any]:
    return chen_donaldson_sun_kahler_shield.list_ke_metrics()


@router.post("/evaluate-cds")
def evaluate_cds(payload: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    return chen_donaldson_sun_kahler_shield.evaluate_cds(payload)


@router.get("/metrics")
def get_metrics() -> Dict[str, Any]:
    return chen_donaldson_sun_kahler_shield.get_metrics()
