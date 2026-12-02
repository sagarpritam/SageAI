from fastapi import APIRouter
from pydantic import BaseModel

from app.services.addington_thomas_cubic_fourfold_barrier import (
    get_addington_thomas_barrier,
)

router = APIRouter(prefix="/api/addington-thomas", tags=["addington-thomas"])


class EvaluateK3Request(BaseModel):
    fourfold_id: str
    discriminant_d: int = 14


@router.get("/fourfolds")
def list_fourfolds():
    return {"fourfolds": get_addington_thomas_barrier().list_fourfolds()}


@router.post("/evaluate-k3")
def evaluate_k3(req: EvaluateK3Request):
    return get_addington_thomas_barrier().evaluate_k3(
        req.fourfold_id, req.discriminant_d
    )


@router.get("/metrics")
def get_metrics():
    return get_addington_thomas_barrier().get_metrics()
