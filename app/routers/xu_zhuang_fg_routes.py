from typing import Any, Dict, Optional

from fastapi import APIRouter

from app.services.xu_zhuang_finite_generation_barrier import (
    xu_zhuang_finite_generation_barrier,
)

router = APIRouter(
    prefix="/api/xu-zhuang-fg", tags=["Wave 90 - Xu-Zhuang Finite Generation"]
)


@router.get("/rings")
def list_rings() -> Dict[str, Any]:
    return xu_zhuang_finite_generation_barrier.list_rings()


@router.post("/evaluate-fg")
def evaluate_fg(payload: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    return xu_zhuang_finite_generation_barrier.evaluate_fg(payload)


@router.get("/metrics")
def get_metrics() -> Dict[str, Any]:
    return xu_zhuang_finite_generation_barrier.get_metrics()
