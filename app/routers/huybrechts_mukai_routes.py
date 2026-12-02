from fastapi import APIRouter
from pydantic import BaseModel

from app.services.huybrechts_mukai_lattice_barrier import get_huybrechts_mukai_barrier

router = APIRouter(prefix="/api/huybrechts-mukai", tags=["huybrechts-mukai"])


class EvaluateMukaiRequest(BaseModel):
    surface_id: str
    rank: int = 24


@router.get("/surfaces")
def list_surfaces():
    return {"surfaces": get_huybrechts_mukai_barrier().list_surfaces()}


@router.post("/evaluate-mukai")
def evaluate_mukai(req: EvaluateMukaiRequest):
    return get_huybrechts_mukai_barrier().evaluate_mukai(req.surface_id, req.rank)


@router.get("/metrics")
def get_metrics():
    return get_huybrechts_mukai_barrier().get_metrics()
