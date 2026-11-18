from fastapi import APIRouter
from pydantic import BaseModel, Field
from typing import Dict, Any, List, Optional
from app.services.security.hfgw_cryptographic_perimeter import HfgwCryptographicService

router = APIRouter(prefix="/api/security/hfgw-cryptographic-perimeter", tags=["HFGW Cryptographic Perimeter"])
service = HfgwCryptographicService()


class BeaconRequest(BaseModel):
    node_id: Optional[str] = Field("hfgw-node-geneva-cern-01", description="Interferometer node ID")
    entropy_bits: Optional[int] = Field(4096, description="Cryptographic beacon entropy bits")


@router.get("/posture")
def get_posture() -> Dict[str, Any]:
    return service.get_posture()


@router.get("/interferometers")
def list_interferometers() -> List[Dict[str, Any]]:
    return service.list_interferometers()


@router.post("/generate-spacetime-beacon")
def generate_spacetime_beacon(payload: BeaconRequest) -> Dict[str, Any]:
    return service.generate_spacetime_beacon(
        node_id=payload.node_id or "hfgw-node-geneva-cern-01",
        entropy_bits=payload.entropy_bits or 4096,
    )
