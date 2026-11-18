from fastapi import APIRouter
from pydantic import BaseModel, Field
from typing import Dict, Any, List, Optional
from app.services.security.tachyon_telemetry_array import TachyonTelemetryService

router = APIRouter(prefix="/api/security/tachyon-telemetry", tags=["Tachyon Telemetry Array"])
service = TachyonTelemetryService()


class VerifyLinkRequest(BaseModel):
    node_id: Optional[str] = Field("node-voyager-nexus-01", description="Deep space node ID")
    packets: Optional[int] = Field(65536, description="Test packets to verify")


@router.get("/posture")
def get_posture() -> Dict[str, Any]:
    return service.get_posture()


@router.get("/nodes")
def list_nodes() -> List[Dict[str, Any]]:
    return service.list_nodes()


@router.post("/verify-link")
def verify_link(payload: VerifyLinkRequest) -> Dict[str, Any]:
    return service.verify_link(
        node_id=payload.node_id or "node-voyager-nexus-01",
        packets=payload.packets if payload.packets is not None else 65536,
    )
