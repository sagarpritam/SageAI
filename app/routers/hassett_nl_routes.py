from fastapi import APIRouter
from pydantic import BaseModel

from app.services.hassett_noether_lefschetz_divisor_firewall import (
    get_hassett_nl_firewall,
)

router = APIRouter(prefix="/api/hassett-nl", tags=["hassett-nl"])


class EvaluateDivisorRequest(BaseModel):
    divisor_id: str
    discriminant_d: int = 14


@router.get("/divisors")
def list_divisors():
    return {"divisors": get_hassett_nl_firewall().list_divisors()}


@router.post("/evaluate-divisor")
def evaluate_divisor(req: EvaluateDivisorRequest):
    return get_hassett_nl_firewall().evaluate_divisor(
        req.divisor_id, req.discriminant_d
    )


@router.get("/metrics")
def get_metrics():
    return get_hassett_nl_firewall().get_metrics()
