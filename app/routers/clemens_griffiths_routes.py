from fastapi import APIRouter
from pydantic import BaseModel

from app.services.clemens_griffiths_intermediate_jacobian_firewall import (
    get_clemens_griffiths_firewall,
)

router = APIRouter(prefix="/api/clemens-griffiths", tags=["clemens-griffiths"])


class EvaluateJacobianRequest(BaseModel):
    jacobian_id: str
    h21_dimension: int = 5


@router.get("/jacobians")
def list_jacobians():
    return {"jacobians": get_clemens_griffiths_firewall().list_jacobians()}


@router.post("/evaluate-jacobian")
def evaluate_jacobian(req: EvaluateJacobianRequest):
    return get_clemens_griffiths_firewall().evaluate_jacobian(
        req.jacobian_id, req.h21_dimension
    )


@router.get("/metrics")
def get_metrics():
    return get_clemens_griffiths_firewall().get_metrics()
