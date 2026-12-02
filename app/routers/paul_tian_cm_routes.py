from typing import Any, Dict, Optional

from fastapi import APIRouter

from app.services.paul_tian_cm_stability_barrier import paul_tian_cm_stability_barrier

router = APIRouter(
    prefix="/api/paul-tian-cm", tags=["Wave 88 - Paul-Tian CM Stability"]
)


@router.get("/discriminants")
def list_discriminants() -> Dict[str, Any]:
    return paul_tian_cm_stability_barrier.list_discriminants()


@router.post("/evaluate-cm-stability")
def evaluate_cm_stability(payload: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    return paul_tian_cm_stability_barrier.evaluate_cm_stability(payload)


@router.get("/metrics")
def get_metrics() -> Dict[str, Any]:
    return paul_tian_cm_stability_barrier.get_metrics()
