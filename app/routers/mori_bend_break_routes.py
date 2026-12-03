from typing import Any, Dict, Optional

from fastapi import APIRouter

from app.services.mori_bend_and_break_shield import get_mori_bend_shield

router = APIRouter(
    prefix="/api/mori-bend-break", tags=["Wave 84 - Mori Bend-and-Break"]
)


@router.get("/curves")
def list_curves() -> Dict[str, Any]:
    return {"curves": get_mori_bend_shield().list_rays()}


@router.post("/evaluate-bend-break")
def evaluate_bend_break(payload: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    data = payload or {}
    ray_id = str(data.get("ray_id", "mori-ray-3fold"))
    dimension = int(data.get("dimension", 3))
    return get_mori_bend_shield().evaluate_bend(ray_id=ray_id, dimension=dimension)


@router.get("/metrics")
def get_metrics() -> Dict[str, Any]:
    return get_mori_bend_shield().get_metrics()
