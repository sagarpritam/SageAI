from fastapi import APIRouter
from pydantic import BaseModel

from app.services.shokurov_rational_connectedness_shield import get_shokurov_rc_shield

router = APIRouter(prefix="/api/shokurov-rc", tags=["shokurov-rc"])


class EvaluateRcRequest(BaseModel):
    fibration_id: str
    dimension: int = 3
    pl_flip_depth: int = 2


@router.get("/fibrations")
def list_fibrations():
    return {"fibrations": get_shokurov_rc_shield().list_fibrations()}


@router.post("/evaluate-rc")
def evaluate_rc(req: EvaluateRcRequest):
    return get_shokurov_rc_shield().evaluate_rc(
        req.fibration_id, req.dimension, req.pl_flip_depth
    )


@router.get("/metrics")
def get_metrics():
    return get_shokurov_rc_shield().get_metrics()
