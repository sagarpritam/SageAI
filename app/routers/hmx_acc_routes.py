from fastapi import APIRouter
from pydantic import BaseModel

from app.services.hacon_mckernan_xu_acc_lct_barrier import get_hmx_acc_barrier

router = APIRouter(prefix="/api/hmx-acc", tags=["hmx-acc"])


class EvaluateAccRequest(BaseModel):
    chain_id: str
    dimension: int
    lct_value: float


@router.get("/chains")
def list_chains():
    return {"chains": get_hmx_acc_barrier().list_chains()}


@router.post("/evaluate-acc")
def evaluate_acc(req: EvaluateAccRequest):
    return get_hmx_acc_barrier().evaluate_acc(
        req.chain_id, req.dimension, req.lct_value
    )


@router.get("/metrics")
def get_metrics():
    return get_hmx_acc_barrier().get_metrics()
