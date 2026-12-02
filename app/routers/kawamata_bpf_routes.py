from fastapi import APIRouter
from pydantic import BaseModel

from app.services.kawamata_basepoint_free_firewall import get_kawamata_bpf_firewall

router = APIRouter(prefix="/api/kawamata-bpf", tags=["kawamata-bpf"])


class EvaluateBpfRequest(BaseModel):
    divisor_id: str
    multiple_m: int = 6
    nef_and_big: bool = True


@router.get("/divisors")
def list_divisors():
    return {"divisors": get_kawamata_bpf_firewall().list_divisors()}


@router.post("/evaluate-bpf")
def evaluate_bpf(req: EvaluateBpfRequest):
    return get_kawamata_bpf_firewall().evaluate_bpf(
        req.divisor_id, req.multiple_m, req.nef_and_big
    )


@router.get("/metrics")
def get_metrics():
    return get_kawamata_bpf_firewall().get_metrics()
