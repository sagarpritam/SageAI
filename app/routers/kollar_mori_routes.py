from typing import Any, Dict, Optional

from fastapi import APIRouter

from app.services.kollar_mori_birational_shield import kollar_mori_birational_shield

router = APIRouter(prefix="/api/kollar-mori", tags=["Wave 83 - Kollar-Mori MMP"])


@router.get("/contractions")
def list_contractions() -> Dict[str, Any]:
    return kollar_mori_birational_shield.list_contractions()


@router.post("/evaluate-mmp")
def evaluate_mmp(payload: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    return kollar_mori_birational_shield.evaluate_mmp(payload)


@router.get("/metrics")
def get_metrics() -> Dict[str, Any]:
    return kollar_mori_birational_shield.get_metrics()
