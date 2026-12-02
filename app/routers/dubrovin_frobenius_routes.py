from typing import Any, Dict, Optional

from fastapi import APIRouter

from app.services.dubrovin_frobenius_manifold_shield import (
    dubrovin_frobenius_manifold_shield,
)

router = APIRouter(
    prefix="/api/dubrovin-frobenius", tags=["Wave 80 - Dubrovin Frobenius"]
)


@router.get("/manifolds")
def list_manifolds() -> Dict[str, Any]:
    return dubrovin_frobenius_manifold_shield.list_manifolds()


@router.post("/evaluate-frobenius")
def evaluate_frobenius(payload: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    return dubrovin_frobenius_manifold_shield.evaluate_frobenius(payload)


@router.get("/metrics")
def get_metrics() -> Dict[str, Any]:
    return dubrovin_frobenius_manifold_shield.get_metrics()
