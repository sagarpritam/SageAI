from fastapi import APIRouter
from pydantic import BaseModel

from app.services.kuznetsov_homological_projective_duality_shield import (
    get_kuznetsov_hpd_shield,
)

router = APIRouter(prefix="/api/kuznetsov-hpd", tags=["kuznetsov-hpd"])


class EvaluateHpdRequest(BaseModel):
    category_id: str
    lefschetz_length: int = 3


@router.get("/categories")
def list_categories():
    return {"categories": get_kuznetsov_hpd_shield().list_categories()}


@router.post("/evaluate-hpd")
def evaluate_hpd(req: EvaluateHpdRequest):
    return get_kuznetsov_hpd_shield().evaluate_hpd(
        req.category_id, req.lefschetz_length
    )


@router.get("/metrics")
def get_metrics():
    return get_kuznetsov_hpd_shield().get_metrics()
