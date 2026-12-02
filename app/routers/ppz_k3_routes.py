from fastapi import APIRouter
from pydantic import BaseModel

from app.services.perry_pertusi_zhao_k3_category_barrier import get_ppz_k3_barrier

router = APIRouter(prefix="/api/ppz-k3", tags=["ppz-k3"])


class EvaluateCategoryRequest(BaseModel):
    category_id: str
    serre_dim: int = 2


@router.get("/categories")
def list_categories():
    return {"categories": get_ppz_k3_barrier().list_categories()}


@router.post("/evaluate-category")
def evaluate_category(req: EvaluateCategoryRequest):
    return get_ppz_k3_barrier().evaluate_category(req.category_id, req.serre_dim)


@router.get("/metrics")
def get_metrics():
    return get_ppz_k3_barrier().get_metrics()
