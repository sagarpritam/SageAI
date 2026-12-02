from typing import Any, Dict, Optional

from fastapi import APIRouter

from app.services.okounkov_pandharipande_gw_barrier import (
    okounkov_pandharipande_gw_barrier,
)

router = APIRouter(
    prefix="/api/okounkov-pandharipande", tags=["Wave 80 - Okounkov-Pandharipande GW"]
)


@router.get("/correspondences")
def list_correspondences() -> Dict[str, Any]:
    return okounkov_pandharipande_gw_barrier.list_correspondences()


@router.post("/evaluate-gw-hurwitz")
def evaluate_gw_hurwitz(payload: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    return okounkov_pandharipande_gw_barrier.evaluate_gw_hurwitz(payload)


@router.get("/metrics")
def get_metrics() -> Dict[str, Any]:
    return okounkov_pandharipande_gw_barrier.get_metrics()
