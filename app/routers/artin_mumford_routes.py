from fastapi import APIRouter
from pydantic import BaseModel

from app.services.artin_mumford_brauer_torsion_shield import get_artin_mumford_shield

router = APIRouter(prefix="/api/artin-mumford", tags=["artin-mumford"])


class EvaluateTorsionRequest(BaseModel):
    bundle_id: str
    torsion_order: int = 2


@router.get("/bundles")
def list_bundles():
    return {"bundles": get_artin_mumford_shield().list_bundles()}


@router.post("/evaluate-torsion")
def evaluate_torsion(req: EvaluateTorsionRequest):
    return get_artin_mumford_shield().evaluate_torsion(req.bundle_id, req.torsion_order)


@router.get("/metrics")
def get_metrics():
    return get_artin_mumford_shield().get_metrics()
