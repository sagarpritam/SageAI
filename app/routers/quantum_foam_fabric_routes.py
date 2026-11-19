from typing import Optional
from fastapi import APIRouter
from pydantic import BaseModel

from app.services.infrastructure.quantum_foam_fabric import QuantumFoamFabricService

router = APIRouter(prefix="/api/infrastructure/quantum-foam-fabric", tags=["quantum-foam-fabric"])
service = QuantumFoamFabricService()


class StabilizeThroatRequest(BaseModel):
    node_id: str
    target_flux_yotta_qbits: Optional[float] = 600.0
    flux_stabilization_planck: Optional[float] = 1.38


@router.get("/telemetry")
def get_telemetry():
    return service.get_telemetry()


@router.get("/nodes")
def list_nodes():
    return service.list_nodes()


@router.post("/stabilize-throat")
def stabilize_throat(req: StabilizeThroatRequest):
    return service.stabilize_throat(
        node_id=req.node_id,
        target_flux_yotta_qbits=req.target_flux_yotta_qbits or 600.0,
        flux_stabilization_planck=req.flux_stabilization_planck or 1.38,
    )
