from fastapi import APIRouter
from pydantic import BaseModel

from app.services.ogrady_hyperkahler_tenfold_shield import get_ogrady_hk_shield

router = APIRouter(prefix="/api/ogrady-hk", tags=["ogrady-hk"])


class EvaluateHkRequest(BaseModel):
    manifold_id: str
    dimension: int = 10


@router.get("/manifolds")
def list_manifolds():
    return {"manifolds": get_ogrady_hk_shield().list_manifolds()}


@router.post("/evaluate-hk")
def evaluate_hk(req: EvaluateHkRequest):
    return get_ogrady_hk_shield().evaluate_hk(req.manifold_id, req.dimension)


@router.get("/metrics")
def get_metrics():
    return get_ogrady_hk_shield().get_metrics()
