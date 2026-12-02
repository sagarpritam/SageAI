from typing import Any, Dict, Optional

from fastapi import APIRouter

from app.services.fujita_odaka_delta_invariant_shield import (
    fujita_odaka_delta_invariant_shield,
)

router = APIRouter(prefix="/api/fujita-odaka", tags=["Wave 86 - Fujita-Odaka Delta"])


@router.get("/valuations")
def list_valuations() -> Dict[str, Any]:
    return fujita_odaka_delta_invariant_shield.list_valuations()


@router.post("/evaluate-delta")
def evaluate_delta(payload: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    return fujita_odaka_delta_invariant_shield.evaluate_delta(payload)


@router.get("/metrics")
def get_metrics() -> Dict[str, Any]:
    return fujita_odaka_delta_invariant_shield.get_metrics()
