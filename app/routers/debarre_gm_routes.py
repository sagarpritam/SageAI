from fastapi import APIRouter
from pydantic import BaseModel

from app.services.debarre_kuznetsov_gushel_mukai_firewall import get_debarre_gm_firewall

router = APIRouter(prefix="/api/debarre-gm", tags=["debarre-gm"])


class EvaluateGmRequest(BaseModel):
    variety_id: str
    dimension: int = 4


@router.get("/varieties")
def list_varieties():
    return {"varieties": get_debarre_gm_firewall().list_varieties()}


@router.post("/evaluate-gm")
def evaluate_gm(req: EvaluateGmRequest):
    return get_debarre_gm_firewall().evaluate_gm(req.variety_id, req.dimension)


@router.get("/metrics")
def get_metrics():
    return get_debarre_gm_firewall().get_metrics()
