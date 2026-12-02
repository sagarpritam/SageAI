from typing import Any, Dict, Optional

from fastapi import APIRouter

from app.services.graber_pandharipande_localization_firewall import (
    graber_pandharipande_localization_firewall,
)

router = APIRouter(
    prefix="/api/graber-pandharipande",
    tags=["Wave 81 - Graber-Pandharipande Localization"],
)


@router.get("/loci")
def list_loci() -> Dict[str, Any]:
    return graber_pandharipande_localization_firewall.list_loci()


@router.post("/evaluate-localization")
def evaluate_localization(payload: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    return graber_pandharipande_localization_firewall.evaluate_localization(payload)


@router.get("/metrics")
def get_metrics() -> Dict[str, Any]:
    return graber_pandharipande_localization_firewall.get_metrics()
