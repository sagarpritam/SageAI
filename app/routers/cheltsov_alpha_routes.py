from typing import Any, Dict, Optional

from fastapi import APIRouter

from app.services.cheltsov_alpha_invariant_firewall import (
    cheltsov_alpha_invariant_firewall,
)

router = APIRouter(
    prefix="/api/cheltsov-alpha", tags=["Wave 85 - Cheltsov Alpha-Invariant"]
)


@router.get("/invariants")
def list_invariants() -> Dict[str, Any]:
    return cheltsov_alpha_invariant_firewall.list_invariants()


@router.post("/evaluate-alpha")
def evaluate_alpha(payload: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    return cheltsov_alpha_invariant_firewall.evaluate_alpha(payload)


@router.get("/metrics")
def get_metrics() -> Dict[str, Any]:
    return cheltsov_alpha_invariant_firewall.get_metrics()
