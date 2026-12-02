from fastapi import APIRouter
from pydantic import BaseModel

from app.services.corti_pukhlikov_birational_rigidity_firewall import (
    get_corti_rigidity_firewall,
)

router = APIRouter(prefix="/api/corti-rigidity", tags=["corti-rigidity"])


class EvaluateRigidityRequest(BaseModel):
    variety_id: str
    dimension: int = 3
    noether_fano_satisfied: bool = True


@router.get("/varieties")
def list_varieties():
    return {"varieties": get_corti_rigidity_firewall().list_varieties()}


@router.post("/evaluate-rigidity")
def evaluate_rigidity(req: EvaluateRigidityRequest):
    return get_corti_rigidity_firewall().evaluate_rigidity(
        req.variety_id, req.dimension, req.noether_fano_satisfied
    )


@router.get("/metrics")
def get_metrics():
    return get_corti_rigidity_firewall().get_metrics()
