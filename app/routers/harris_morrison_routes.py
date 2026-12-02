from typing import Any, Dict, Optional

from fastapi import APIRouter

from app.services.harris_morrison_moduli_barrier import harris_morrison_moduli_barrier

router = APIRouter(
    prefix="/api/harris-morrison", tags=["Wave 82 - Harris-Morrison Moduli"]
)


@router.get("/moduli")
def list_moduli() -> Dict[str, Any]:
    return harris_morrison_moduli_barrier.list_moduli()


@router.post("/evaluate-moduli")
def evaluate_moduli(payload: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    return harris_morrison_moduli_barrier.evaluate_moduli(payload)


@router.get("/metrics")
def get_metrics() -> Dict[str, Any]:
    return harris_morrison_moduli_barrier.get_metrics()
