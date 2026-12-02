from typing import Any, Dict, Optional

from fastapi import APIRouter

from app.services.zhuang_optimal_destabilization_shield import (
    zhuang_optimal_destabilization_shield,
)

router = APIRouter(
    prefix="/api/zhuang-destabilization", tags=["Wave 90 - Zhuang Destabilization"]
)


@router.get("/valuations")
def list_valuations() -> Dict[str, Any]:
    return zhuang_optimal_destabilization_shield.list_valuations()


@router.post("/evaluate-destabilization")
def evaluate_destabilization(
    payload: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    return zhuang_optimal_destabilization_shield.evaluate_destabilization(payload)


@router.get("/metrics")
def get_metrics() -> Dict[str, Any]:
    return zhuang_optimal_destabilization_shield.get_metrics()
