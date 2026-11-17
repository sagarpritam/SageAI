"""
FastAPI Router for Autonomous Continuous Post-Quantum Firmware Attestation & Hardware Root-of-Trust (RoT) TPM/DICE Sentinel
"""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from typing import Any, Dict, List, Optional
from app.services.security.firmware_rot_attestation import firmware_rot_service

router = APIRouter(prefix="/api/security/firmware-rot", tags=["firmware-rot"])


class AttestNodeRequest(BaseModel):
    node_id: str = Field(..., description="Target node identifier to cryptographically measure")
    nonce: Optional[str] = Field(None, description="Optional anti-replay nonce challenge")


@router.get("/metrics")
async def get_firmware_rot_metrics() -> Dict[str, Any]:
    """Retrieve aggregate hardware firmware Root-of-Trust attestation metrics."""
    return firmware_rot_service.get_metrics()


@router.get("/enclaves")
async def get_firmware_rot_enclaves() -> List[Dict[str, Any]]:
    """Retrieve status and PCR measurements for all hardware enclaves and nodes."""
    return firmware_rot_service.get_enclaves()


@router.post("/attest-node")
async def attest_node(req: AttestNodeRequest) -> Dict[str, Any]:
    """Trigger real-time NIST SP 800-193 cryptographic attestation measurement on a node."""
    try:
        return firmware_rot_service.attest_node(node_id=req.node_id, nonce=req.nonce)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
