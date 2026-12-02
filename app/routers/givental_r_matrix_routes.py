from typing import Any, Dict, Optional

from fastapi import APIRouter

from app.services.givental_quantization_r_matrix_firewall import (
    givental_quantization_r_matrix_firewall,
)

router = APIRouter(
    prefix="/api/givental-r-matrix", tags=["Wave 79 - Givental R-Matrix"]
)


@router.get("/operators")
def list_operators() -> Dict[str, Any]:
    return givental_quantization_r_matrix_firewall.list_operators()


@router.post("/evaluate-r-matrix")
def evaluate_r_matrix(payload: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    return givental_quantization_r_matrix_firewall.evaluate_r_matrix(payload)


@router.get("/metrics")
def get_metrics() -> Dict[str, Any]:
    return givental_quantization_r_matrix_firewall.get_metrics()
