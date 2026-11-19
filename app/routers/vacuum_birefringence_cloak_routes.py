from typing import Optional
from fastapi import APIRouter
from pydantic import BaseModel

from app.services.security.vacuum_birefringence_cloak import VacuumBirefringenceCloakService

router = APIRouter(prefix="/api/security/vacuum-birefringence-cloak", tags=["vacuum-birefringence-cloak"])
service = VacuumBirefringenceCloakService()


class ModulatePolarizationRequest(BaseModel):
    node_id: str
    target_field_tesla: Optional[float] = 2.6e9
    delta_n: Optional[float] = 4.1e-10


@router.get("/status")
def get_status():
    return service.get_status()


@router.get("/nodes")
def list_nodes():
    return service.list_nodes()


@router.post("/modulate")
def modulate_polarization(req: ModulatePolarizationRequest):
    return service.modulate_polarization(
        node_id=req.node_id,
        target_field_tesla=req.target_field_tesla or 2.6e9,
        delta_n=req.delta_n or 4.1e-10,
    )
