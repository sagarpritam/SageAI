from fastapi import APIRouter
from pydantic import BaseModel

from app.services.bchm_minimal_model_firewall import get_bchm_mmp_firewall

router = APIRouter(prefix="/api/bchm-mmp", tags=["bchm-mmp"])


class EvaluateMmpRequest(BaseModel):
    run_id: str
    pair_type: str
    flips_count: int


@router.get("/runs")
def list_runs():
    return {"runs": get_bchm_mmp_firewall().list_runs()}


@router.post("/evaluate-mmp")
def evaluate_mmp(req: EvaluateMmpRequest):
    return get_bchm_mmp_firewall().evaluate_mmp(
        req.run_id, req.pair_type, req.flips_count
    )


@router.get("/metrics")
def get_metrics():
    return get_bchm_mmp_firewall().get_metrics()
