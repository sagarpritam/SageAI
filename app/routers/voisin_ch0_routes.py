from fastapi import APIRouter
from pydantic import BaseModel

from app.services.voisin_universal_ch0_triviality_barrier import get_voisin_ch0_barrier

router = APIRouter(prefix="/api/voisin-ch0", tags=["voisin-ch0"])


class EvaluateCh0Request(BaseModel):
    variety_id: str
    dimension: int = 3
    ch0_trivial: bool = False


@router.get("/varieties")
def list_varieties():
    return {"varieties": get_voisin_ch0_barrier().list_varieties()}


@router.post("/evaluate-ch0")
def evaluate_ch0(req: EvaluateCh0Request):
    return get_voisin_ch0_barrier().evaluate_ch0(
        req.variety_id, req.dimension, req.ch0_trivial
    )


@router.get("/metrics")
def get_metrics():
    return get_voisin_ch0_barrier().get_metrics()
