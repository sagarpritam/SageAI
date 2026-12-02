from fastapi import APIRouter
from pydantic import BaseModel

from app.services.yau_calabi_ricci_flat_firewall import get_yau_calabi_firewall

router = APIRouter(prefix="/api/yau-calabi", tags=["yau-calabi"])


class EvaluateMetricRequest(BaseModel):
    manifold_id: str
    c1_vanishes: bool = True


@router.get("/manifolds")
def list_manifolds():
    return {"manifolds": get_yau_calabi_firewall().list_manifolds()}


@router.post("/evaluate-metric")
def evaluate_metric(req: EvaluateMetricRequest):
    return get_yau_calabi_firewall().evaluate_metric(req.manifold_id, req.c1_vanishes)


@router.get("/metrics")
def get_metrics():
    return get_yau_calabi_firewall().get_metrics()
