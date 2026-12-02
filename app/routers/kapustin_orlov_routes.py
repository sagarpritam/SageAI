from typing import Any, Dict, Optional

from fastapi import APIRouter

from app.services.kapustin_orlov_b_model_shield import kapustin_orlov_b_model_shield

router = APIRouter(
    prefix="/api/kapustin-orlov", tags=["Wave 79 - Kapustin-Orlov B-Model"]
)


@router.get("/factorizations")
def list_factorizations() -> Dict[str, Any]:
    return kapustin_orlov_b_model_shield.list_factorizations()


@router.post("/evaluate-b-model")
def evaluate_b_model(payload: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    return kapustin_orlov_b_model_shield.evaluate_b_model(payload)


@router.get("/metrics")
def get_metrics() -> Dict[str, Any]:
    return kapustin_orlov_b_model_shield.get_metrics()
