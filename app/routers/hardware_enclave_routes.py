"""
FastAPI Routes for Hardware Enclave (Intel SGX / AWS Nitro) Attestation Module.
"""

from fastapi import APIRouter
from pydantic import BaseModel
from app.services.security.hardware_enclave_attestation import hardware_enclave_engine

router = APIRouter(prefix="/api/security/hardware-enclave", tags=["Hardware Enclave Attestation"])


class AttestNodeRequest(BaseModel):
    node_id: str = "ENCLAVE-SGX-US-EAST"


@router.get("/nodes")
async def list_enclave_nodes():
    """List edge POP confidential computing enclave nodes and PCR measurements."""
    return hardware_enclave_engine.list_nodes()


@router.get("/metrics")
async def get_enclave_metrics():
    """Get confidential computing metrics, isolated memory pools, and zero-leakage status."""
    return hardware_enclave_engine.get_metrics()


@router.post("/attest")
async def attest_enclave_node(payload: AttestNodeRequest):
    """Run remote cryptographic attestation on an edge hardware enclave."""
    return hardware_enclave_engine.run_attestation(node_id=payload.node_id)
