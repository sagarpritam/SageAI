from fastapi import APIRouter
from pydantic import BaseModel

from app.services.markman_monodromy_torelli_firewall import get_markman_torelli_firewall

router = APIRouter(prefix="/api/markman-torelli", tags=["markman-torelli"])


class EvaluateTorelliRequest(BaseModel):
    orbit_id: str
    monodromy_group: str = "O+(Lambda_K3n)"


@router.get("/orbits")
def list_orbits():
    return {"orbits": get_markman_torelli_firewall().list_orbits()}


@router.post("/evaluate-torelli")
def evaluate_torelli(req: EvaluateTorelliRequest):
    return get_markman_torelli_firewall().evaluate_torelli(
        req.orbit_id, req.monodromy_group
    )


@router.get("/metrics")
def get_metrics():
    return get_markman_torelli_firewall().get_metrics()
