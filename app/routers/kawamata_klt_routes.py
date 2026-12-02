from typing import Any, Dict, Optional

from fastapi import APIRouter

from app.services.kawamata_log_discrepancy_firewall import (
    kawamata_log_discrepancy_firewall,
)

router = APIRouter(prefix="/api/kawamata-klt", tags=["Wave 83 - Kawamata KLT"])


@router.get("/pairs")
def list_pairs() -> Dict[str, Any]:
    return kawamata_log_discrepancy_firewall.list_pairs()


@router.post("/evaluate-klt")
def evaluate_klt(payload: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    return kawamata_log_discrepancy_firewall.evaluate_klt(payload)


@router.get("/metrics")
def get_metrics() -> Dict[str, Any]:
    return kawamata_log_discrepancy_firewall.get_metrics()
