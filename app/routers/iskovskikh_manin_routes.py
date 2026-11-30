from fastapi import APIRouter
from typing import Any, Dict, Optional

from app.services.iskovskikh_manin_birational_rigidity_shield import (
    iskovskikh_manin_birational_rigidity_shield,
)

router = APIRouter(prefix="/api/iskovskikh-manin", tags=["Wave 85 - Iskovskikh-Manin Rigidity"])


@router.get("/quartics")
def list_quartics() -> Dict[str, Any]:
    return iskovskikh_manin_birational_rigidity_shield.list_quartics()


@router.post("/evaluate-rigidity")
def evaluate_rigidity(payload: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    return iskovskikh_manin_birational_rigidity_shield.evaluate_rigidity(payload)


@router.get("/metrics")
def get_metrics() -> Dict[str, Any]:
    return iskovskikh_manin_birational_rigidity_shield.get_metrics()
