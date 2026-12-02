from fastapi import APIRouter
from pydantic import BaseModel

from app.services.colliot_thelene_pirutka_unramified_firewall import (
    get_ct_pirutka_firewall,
)

router = APIRouter(prefix="/api/ct-pirutka", tags=["ct-pirutka"])


class EvaluateUnramifiedRequest(BaseModel):
    family_id: str
    cohomology_degree: int = 2


@router.get("/families")
def list_families():
    return {"families": get_ct_pirutka_firewall().list_families()}


@router.post("/evaluate-unramified")
def evaluate_unramified(req: EvaluateUnramifiedRequest):
    return get_ct_pirutka_firewall().evaluate_unramified(
        req.family_id, req.cohomology_degree
    )


@router.get("/metrics")
def get_metrics():
    return get_ct_pirutka_firewall().get_metrics()
