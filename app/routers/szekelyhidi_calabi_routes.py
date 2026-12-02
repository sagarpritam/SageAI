from typing import Any, Dict, Optional

from fastapi import APIRouter

from app.services.szekelyhidi_calabi_flow_shield import szekelyhidi_calabi_flow_shield

router = APIRouter(
    prefix="/api/szekelyhidi-calabi", tags=["Wave 88 - Szekelyhidi Calabi Flow"]
)


@router.get("/flows")
def list_flows() -> Dict[str, Any]:
    return szekelyhidi_calabi_flow_shield.list_flows()


@router.post("/evaluate-calabi-flow")
def evaluate_calabi_flow(payload: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    return szekelyhidi_calabi_flow_shield.evaluate_calabi_flow(payload)


@router.get("/metrics")
def get_metrics() -> Dict[str, Any]:
    return szekelyhidi_calabi_flow_shield.get_metrics()
