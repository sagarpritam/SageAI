from fastapi import APIRouter
from typing import Any, Dict, Optional

from app.services.bchm_finite_generation_barrier import bchm_finite_generation_barrier

router = APIRouter(prefix="/api/bchm-mmp", tags=["Wave 83 - BCHM Finite Generation"])


@router.get("/rings")
def list_rings() -> Dict[str, Any]:
    return bchm_finite_generation_barrier.list_rings()


@router.post("/evaluate-bchm")
def evaluate_bchm(payload: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    return bchm_finite_generation_barrier.evaluate_bchm(payload)


@router.get("/metrics")
def get_metrics() -> Dict[str, Any]:
    return bchm_finite_generation_barrier.get_metrics()
