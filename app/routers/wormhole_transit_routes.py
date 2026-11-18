from fastapi import APIRouter
from pydantic import BaseModel, Field
from typing import Dict, Any, List, Optional
from app.services.security.wormhole_transit_perimeter import WormholeTransitPerimeterService

router = APIRouter(prefix="/api/security/wormhole-transit", tags=["Wormhole Transit Perimeter"])
service = WormholeTransitPerimeterService()


class StabilizeThroatRequest(BaseModel):
    gate_id: Optional[str] = Field("gate-sol-centauri-nexus-01", description="Wormhole gate ID")
    exotic_mass_kg: Optional[float] = Field(1.5e15, description="Exotic negative mass injected in kg")


@router.get("/posture")
def get_posture() -> Dict[str, Any]:
    return service.get_posture()


@router.get("/gates")
def list_gates() -> List[Dict[str, Any]]:
    return service.list_gates()


@router.post("/stabilize-throat")
def stabilize_throat(payload: StabilizeThroatRequest) -> Dict[str, Any]:
    return service.stabilize_throat(
        gate_id=payload.gate_id or "gate-sol-centauri-nexus-01",
        exotic_mass_kg=payload.exotic_mass_kg if payload.exotic_mass_kg is not None else 1.5e15,
    )
