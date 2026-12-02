from fastapi import APIRouter
from pydantic import BaseModel

from app.services.bayer_macri_bridgeland_stability_shield import get_bayer_macri_shield

router = APIRouter(prefix="/api/bayer-macri", tags=["bayer-macri"])


class EvaluateStabilityRequest(BaseModel):
    moduli_id: str
    mukai_vector_sq: int = 2


@router.get("/moduli")
def list_moduli():
    return {"moduli": get_bayer_macri_shield().list_moduli()}


@router.post("/evaluate-stability")
def evaluate_stability(req: EvaluateStabilityRequest):
    return get_bayer_macri_shield().evaluate_stability(
        req.moduli_id, req.mukai_vector_sq
    )


@router.get("/metrics")
def get_metrics():
    return get_bayer_macri_shield().get_metrics()
