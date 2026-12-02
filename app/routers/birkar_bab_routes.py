from fastapi import APIRouter
from pydantic import BaseModel

from app.services.birkar_bab_boundedness_shield import get_birkar_bab_shield

router = APIRouter(prefix="/api/birkar-bab", tags=["birkar-bab"])


class EvaluateBabRequest(BaseModel):
    family_id: str
    epsilon_lc: float
    dimension: int = 3


@router.get("/families")
def list_families():
    return {"families": get_birkar_bab_shield().list_families()}


@router.post("/evaluate-bab")
def evaluate_bab(req: EvaluateBabRequest):
    return get_birkar_bab_shield().evaluate_bab(
        req.family_id, req.epsilon_lc, req.dimension
    )


@router.get("/metrics")
def get_metrics():
    return get_birkar_bab_shield().get_metrics()
