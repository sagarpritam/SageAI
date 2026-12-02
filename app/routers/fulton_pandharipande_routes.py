from typing import Any, Dict, Optional

from fastapi import APIRouter

from app.services.fulton_pandharipande_maps_shield import (
    fulton_pandharipande_maps_shield,
)

router = APIRouter(
    prefix="/api/fulton-pandharipande", tags=["Wave 82 - Fulton-Pandharipande Maps"]
)


@router.get("/spaces")
def list_spaces() -> Dict[str, Any]:
    return fulton_pandharipande_maps_shield.list_spaces()


@router.post("/evaluate-stable-maps")
def evaluate_stable_maps(payload: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    return fulton_pandharipande_maps_shield.evaluate_stable_maps(payload)


@router.get("/metrics")
def get_metrics() -> Dict[str, Any]:
    return fulton_pandharipande_maps_shield.get_metrics()
