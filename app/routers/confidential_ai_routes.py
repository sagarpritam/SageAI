from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional
from app.services.security.confidential_ai_enclave import confidential_ai_enclave

router = APIRouter(prefix="/api/security/confidential-ai", tags=["Confidential AI Enclave"])

class AttestClusterRequest(BaseModel):
    cluster_id: Optional[str] = "cc-cluster-us-east-h100"

@router.get("/posture")
def get_enclave_posture():
    return confidential_ai_enclave.get_enclave_posture()

@router.get("/clusters")
def get_clusters():
    return confidential_ai_enclave.get_clusters()

@router.post("/attest-enclave")
def attest_enclave(payload: AttestClusterRequest):
    return confidential_ai_enclave.attest_enclave_node(
        cluster_id=payload.cluster_id or "cc-cluster-us-east-h100"
    )
