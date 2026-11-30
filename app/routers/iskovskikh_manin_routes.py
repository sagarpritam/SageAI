from fastapi import APIRouter
from pydantic import BaseModel

from app.services.iskovskikh_manin_quartic_barrier import get_iskovskikh_manin_barrier

router = APIRouter(prefix="/api/iskovskikh-manin", tags=["iskovskikh-manin"])


class EvaluateQuarticRequest(BaseModel):
    quartic_id: str
    degree: int = 4


@router.get("/quartics")
def list_quartics():
    return {"quartics": get_iskovskikh_manin_barrier().list_quartics()}


@router.post("/evaluate-quartic")
def evaluate_quartic(req: EvaluateQuarticRequest):
    return get_iskovskikh_manin_barrier().evaluate_quartic(req.quartic_id, req.degree)


@router.get("/metrics")
def get_metrics():
    return get_iskovskikh_manin_barrier().get_metrics()
