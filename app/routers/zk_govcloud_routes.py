from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional
from app.services.security.zk_govcloud_attestation import zk_govcloud_attestation

router = APIRouter(prefix="/api/security/zk-govcloud", tags=["ZK GovCloud Attestation"])

class ZkProofRequest(BaseModel):
    target_control: Optional[str] = "ALL_325_HIGH_CONTROLS"

@router.get("/posture")
def get_govcloud_posture():
    return zk_govcloud_attestation.get_govcloud_posture()

@router.get("/controls")
def get_nist_controls():
    return zk_govcloud_attestation.get_nist_controls()

@router.post("/generate-proof")
def generate_conmon_proof(payload: ZkProofRequest):
    return zk_govcloud_attestation.generate_conmon_proof(
        target_control=payload.target_control or "ALL_325_HIGH_CONTROLS"
    )
