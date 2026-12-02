from typing import Any, Dict, Optional

from fastapi import APIRouter

from app.services.berman_boucksom_jonsson_firewall import (
    berman_boucksom_jonsson_firewall,
)

router = APIRouter(
    prefix="/api/bbj-variational", tags=["Wave 87 - BBJ Variational K-Stability"]
)


@router.get("/potentials")
def list_potentials() -> Dict[str, Any]:
    return berman_boucksom_jonsson_firewall.list_potentials()


@router.post("/evaluate-bbj")
def evaluate_bbj(payload: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    return berman_boucksom_jonsson_firewall.evaluate_bbj(payload)


@router.get("/metrics")
def get_metrics() -> Dict[str, Any]:
    return berman_boucksom_jonsson_firewall.get_metrics()
