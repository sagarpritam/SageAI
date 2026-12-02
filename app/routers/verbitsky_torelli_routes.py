from fastapi import APIRouter
from pydantic import BaseModel

from app.services.verbitzky_global_torelli_hyperkahler_shield import (
    get_verbitsky_torelli_shield,
)

router = APIRouter(prefix="/api/verbitsky-torelli", tags=["verbitsky-torelli"])


class EvaluateTorelliRequest(BaseModel):
    manifold_id: str
    teichmuller_component: str = "Teich_bir_0"


@router.get("/manifolds")
def list_manifolds():
    return {"manifolds": get_verbitsky_torelli_shield().list_manifolds()}


@router.post("/evaluate-torelli")
def evaluate_torelli(req: EvaluateTorelliRequest):
    return get_verbitsky_torelli_shield().evaluate_torelli(
        req.manifold_id, req.teichmuller_component
    )


@router.get("/metrics")
def get_metrics():
    return get_verbitsky_torelli_shield().get_metrics()
