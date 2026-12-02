from typing import Any, Dict, Optional

from fastapi import APIRouter

from app.services.donaldson_futaki_invariant_firewall import (
    donaldson_futaki_invariant_firewall,
)

router = APIRouter(
    prefix="/api/donaldson-futaki", tags=["Wave 86 - Donaldson-Futaki Invariant"]
)


@router.get("/configs")
def list_configs() -> Dict[str, Any]:
    return donaldson_futaki_invariant_firewall.list_configs()


@router.post("/evaluate-df")
def evaluate_df(payload: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    return donaldson_futaki_invariant_firewall.evaluate_df(payload)


@router.get("/metrics")
def get_metrics() -> Dict[str, Any]:
    return donaldson_futaki_invariant_firewall.get_metrics()
