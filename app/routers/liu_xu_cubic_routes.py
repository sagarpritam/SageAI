from typing import Any, Dict, Optional

from fastapi import APIRouter

from app.services.liu_xu_cubic_fourfold_barrier import liu_xu_cubic_fourfold_barrier

router = APIRouter(prefix="/api/liu-xu-cubic", tags=["Wave 89 - Liu-Xu Cubic Fourfold"])


@router.get("/fourfolds")
def list_fourfolds() -> Dict[str, Any]:
    return liu_xu_cubic_fourfold_barrier.list_fourfolds()


@router.post("/evaluate-cubic")
def evaluate_cubic(payload: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    return liu_xu_cubic_fourfold_barrier.evaluate_cubic(payload)


@router.get("/metrics")
def get_metrics() -> Dict[str, Any]:
    return liu_xu_cubic_fourfold_barrier.get_metrics()
