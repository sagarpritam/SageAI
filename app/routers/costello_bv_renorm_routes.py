from typing import Any, Dict, Optional

from fastapi import APIRouter

from app.services.costello_renormalization_bv_firewall import (
    costello_renormalization_bv_firewall,
)

router = APIRouter(
    prefix="/api/costello-bv-renorm", tags=["Wave 78 - Costello BV Renormalization"]
)


@router.get("/flows")
def list_flows() -> Dict[str, Any]:
    return costello_renormalization_bv_firewall.list_flows()


@router.post("/evaluate-bv-renorm")
def evaluate_bv_renorm(payload: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    return costello_renormalization_bv_firewall.evaluate_bv_renorm(payload)


@router.get("/metrics")
def get_metrics() -> Dict[str, Any]:
    return costello_renormalization_bv_firewall.get_metrics()
