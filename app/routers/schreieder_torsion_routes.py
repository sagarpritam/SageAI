from fastapi import APIRouter
from pydantic import BaseModel

from app.services.schreieder_torsion_rationality_shield import (
    get_schreieder_torsion_shield,
)

router = APIRouter(prefix="/api/schreieder-torsion", tags=["schreieder-torsion"])


class EvaluateTorsionRequest(BaseModel):
    bundle_id: str
    dimension: int = 4
    degree: int = 8


@router.get("/bundles")
def list_bundles():
    return {"bundles": get_schreieder_torsion_shield().list_bundles()}


@router.post("/evaluate-torsion")
def evaluate_torsion(req: EvaluateTorsionRequest):
    return get_schreieder_torsion_shield().evaluate_torsion(
        req.bundle_id, req.dimension, req.degree
    )


@router.get("/metrics")
def get_metrics():
    return get_schreieder_torsion_shield().get_metrics()
