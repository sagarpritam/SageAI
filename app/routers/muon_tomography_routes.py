from fastapi import APIRouter
from pydantic import BaseModel, Field
from typing import Dict, Any, List, Optional
from app.services.security.muon_tomography_network import MuonTomographyService

router = APIRouter(prefix="/api/security/muon-tomography", tags=["Relativistic Muon Tomography Network"])
service = MuonTomographyService()


class MantleScanRequest(BaseModel):
    detector_id: Optional[str] = Field("detector-cerro-tololo-01", description="Detector array ID")
    depth_km: Optional[float] = Field(38.5, description="Target penetration depth in kilometers")


@router.get("/posture")
def get_posture() -> Dict[str, Any]:
    return service.get_posture()


@router.get("/detectors")
def list_detectors() -> List[Dict[str, Any]]:
    return service.list_detectors()


@router.post("/scan-mantle")
def scan_mantle(payload: MantleScanRequest) -> Dict[str, Any]:
    return service.scan_mantle(
        detector_id=payload.detector_id or "detector-cerro-tololo-01",
        depth_km=payload.depth_km if payload.depth_km is not None else 38.5,
    )
