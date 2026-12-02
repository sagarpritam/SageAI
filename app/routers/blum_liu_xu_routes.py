from typing import Any, Dict, Optional

from fastapi import APIRouter

from app.services.blum_liu_xu_moduli_barrier import blum_liu_xu_moduli_barrier

router = APIRouter(prefix="/api/blum-liu-xu", tags=["Wave 86 - Blum-Liu-Xu K-Moduli"])


@router.get("/stacks")
def list_stacks() -> Dict[str, Any]:
    return blum_liu_xu_moduli_barrier.list_stacks()


@router.post("/evaluate-k-moduli")
def evaluate_k_moduli(payload: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    return blum_liu_xu_moduli_barrier.evaluate_k_moduli(payload)


@router.get("/metrics")
def get_metrics() -> Dict[str, Any]:
    return blum_liu_xu_moduli_barrier.get_metrics()
