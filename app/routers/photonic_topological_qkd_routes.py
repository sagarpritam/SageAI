from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional
from app.services.security.photonic_topological_qkd_mesh import PhotonicTopologicalQkdService

router = APIRouter(prefix="/api/security/photonic-topological-qkd", tags=["Photonic Topological QKD"])
service = PhotonicTopologicalQkdService()


class RouteKeyRequest(BaseModel):
    waveguide_id: Optional[str] = "topo-guide-london-dc-01"
    key_bits: Optional[int] = 512


@router.get("/posture")
def get_posture():
    return service.get_posture()


@router.get("/waveguides")
def get_waveguides():
    return service.list_waveguides()


@router.post("/route-key")
def route_key(req: RouteKeyRequest):
    return service.route_key(
        waveguide_id=req.waveguide_id or "topo-guide-london-dc-01",
        key_bits=req.key_bits if req.key_bits is not None else 512,
    )
