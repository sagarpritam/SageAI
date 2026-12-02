from fastapi import APIRouter
from pydantic import BaseModel

from app.services.kontsevich_tschinkel_specialization_barrier import (
    get_kt_specialization_barrier,
)

router = APIRouter(prefix="/api/kt-specialization", tags=["kt-specialization"])


class EvaluateSpecializationRequest(BaseModel):
    variety_id: str
    burnside_invariant: str = "Burn_3(k)"


@router.get("/varieties")
def list_varieties():
    return {"varieties": get_kt_specialization_barrier().list_varieties()}


@router.post("/evaluate-specialization")
def evaluate_specialization(req: EvaluateSpecializationRequest):
    return get_kt_specialization_barrier().evaluate_specialization(
        req.variety_id, req.burnside_invariant
    )


@router.get("/metrics")
def get_metrics():
    return get_kt_specialization_barrier().get_metrics()
