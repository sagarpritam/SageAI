from typing import Any, Dict, Optional

from fastapi import APIRouter

from app.services.mori_bend_and_break_shield import mori_bend_and_break_shield

router = APIRouter(
    prefix="/api/mori-bend-break", tags=["Wave 84 - Mori Bend-and-Break"]
)


@router.get("/curves")
def list_curves() -> Dict[str, Any]:
    return mori_bend_and_break_shield.list_curves()


@router.post("/evaluate-bend-break")
def evaluate_bend_break(payload: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    return mori_bend_and_break_shield.evaluate_bend_break(payload)


@router.get("/metrics")
def get_metrics() -> Dict[str, Any]:
    return mori_bend_and_break_shield.get_metrics()
