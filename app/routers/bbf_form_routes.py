from fastapi import APIRouter
from pydantic import BaseModel

from app.services.beauville_bogomolov_fujiki_form_barrier import get_bbf_form_barrier

router = APIRouter(prefix="/api/bbf-form", tags=["bbf-form"])


class EvaluateBbfRequest(BaseModel):
    form_id: str
    fujiki_constant: int = 3


@router.get("/forms")
def list_forms():
    return {"forms": get_bbf_form_barrier().list_forms()}


@router.post("/evaluate-bbf")
def evaluate_bbf(req: EvaluateBbfRequest):
    return get_bbf_form_barrier().evaluate_bbf(req.form_id, req.fujiki_constant)


@router.get("/metrics")
def get_metrics():
    return get_bbf_form_barrier().get_metrics()
