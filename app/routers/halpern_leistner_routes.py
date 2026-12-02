from typing import Any, Dict, Optional

from fastapi import APIRouter

from app.services.halpern_leistner_theta_stratification_firewall import (
    halpern_leistner_theta_stratification_firewall,
)

router = APIRouter(
    prefix="/api/halpern-leistner", tags=["Wave 90 - Halpern-Leistner Theta"]
)


@router.get("/strata")
def list_strata() -> Dict[str, Any]:
    return halpern_leistner_theta_stratification_firewall.list_strata()


@router.post("/evaluate-theta")
def evaluate_theta(payload: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    return halpern_leistner_theta_stratification_firewall.evaluate_theta(payload)


@router.get("/metrics")
def get_metrics() -> Dict[str, Any]:
    return halpern_leistner_theta_stratification_firewall.get_metrics()
