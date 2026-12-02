from typing import Any, Dict, Optional

from fastapi import APIRouter

from app.services.tian_mabuchi_k_energy_barrier import tian_mabuchi_k_energy_barrier

router = APIRouter(prefix="/api/tian-mabuchi", tags=["Wave 87 - Tian-Mabuchi K-Energy"])


@router.get("/functionals")
def list_functionals() -> Dict[str, Any]:
    return tian_mabuchi_k_energy_barrier.list_functionals()


@router.post("/evaluate-k-energy")
def evaluate_k_energy(payload: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    return tian_mabuchi_k_energy_barrier.evaluate_k_energy(payload)


@router.get("/metrics")
def get_metrics() -> Dict[str, Any]:
    return tian_mabuchi_k_energy_barrier.get_metrics()
