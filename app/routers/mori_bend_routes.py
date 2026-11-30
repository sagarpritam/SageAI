from fastapi import APIRouter
from pydantic import BaseModel

from app.services.mori_bend_and_break_shield import get_mori_bend_shield

router = APIRouter(prefix="/api/mori-bend", tags=["mori-bend"])


class EvaluateBendRequest(BaseModel):
    ray_id: str
    dimension: int = 3


@router.get("/rays")
def list_rays():
    return {"rays": get_mori_bend_shield().list_rays()}


@router.post("/evaluate-bend")
def evaluate_bend(req: EvaluateBendRequest):
    return get_mori_bend_shield().evaluate_bend(req.ray_id, req.dimension)


@router.get("/metrics")
def get_metrics():
    return get_mori_bend_shield().get_metrics()
