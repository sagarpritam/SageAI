from typing import Any, Dict, Optional

from fastapi import APIRouter

from app.services.vakil_murphy_law_firewall import vakil_murphy_law_firewall

router = APIRouter(prefix="/api/vakil-murphy", tags=["Wave 82 - Vakil Murphy's Law"])


@router.get("/singularities")
def list_singularities() -> Dict[str, Any]:
    return vakil_murphy_law_firewall.list_singularities()


@router.post("/evaluate-murphy-law")
def evaluate_murphy_law(payload: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    return vakil_murphy_law_firewall.evaluate_murphy_law(payload)


@router.get("/metrics")
def get_metrics() -> Dict[str, Any]:
    return vakil_murphy_law_firewall.get_metrics()
