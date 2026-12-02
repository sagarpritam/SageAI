from fastapi import APIRouter
from pydantic import BaseModel

from app.services.siu_invariance_plurigenera_barrier import get_siu_plurigenera_barrier

router = APIRouter(prefix="/api/siu-plurigenera", tags=["siu-plurigenera"])


class EvaluatePlurigeneraRequest(BaseModel):
    family_id: str
    genus_order: int = 2


@router.get("/families")
def list_families():
    return {"families": get_siu_plurigenera_barrier().list_families()}


@router.post("/evaluate-plurigenera")
def evaluate_plurigenera(req: EvaluatePlurigeneraRequest):
    return get_siu_plurigenera_barrier().evaluate_plurigenera(
        req.family_id, req.genus_order
    )


@router.get("/metrics")
def get_metrics():
    return get_siu_plurigenera_barrier().get_metrics()
