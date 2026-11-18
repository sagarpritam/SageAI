from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional
from app.services.infrastructure.fusion_tokamak_mesh import fusion_tokamak_mesh

router = APIRouter(prefix="/api/infrastructure/fusion-tokamak", tags=["Fusion Tokamak Mesh"])

class ModulatePlasmaRequest(BaseModel):
    reactor_id: Optional[str] = "reactor-torus-alpha-01"
    throttle_pct: Optional[float] = 100.0

@router.get("/telemetry")
def get_reactor_telemetry():
    return fusion_tokamak_mesh.get_reactor_telemetry()

@router.get("/reactors")
def get_reactors():
    return fusion_tokamak_mesh.get_reactors()

@router.post("/modulate-plasma")
def modulate_plasma(payload: ModulatePlasmaRequest):
    return fusion_tokamak_mesh.modulate_tokamak_plasma(
        reactor_id=payload.reactor_id or "reactor-torus-alpha-01",
        throttle_pct=payload.throttle_pct if payload.throttle_pct is not None else 100.0
    )
