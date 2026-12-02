from typing import Any, Dict, Optional

from fastapi import APIRouter

from app.services.campana_rational_connected_barrier import (
    campana_rational_connected_barrier,
)

router = APIRouter(prefix="/api/campana-rc", tags=["Wave 84 - Campana RC"])


@router.get("/varieties")
def list_varieties() -> Dict[str, Any]:
    return campana_rational_connected_barrier.list_varieties()


@router.post("/evaluate-rc")
def evaluate_rc(payload: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    return campana_rational_connected_barrier.evaluate_rc(payload)


@router.get("/metrics")
def get_metrics() -> Dict[str, Any]:
    return campana_rational_connected_barrier.get_metrics()
