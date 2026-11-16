"""
FastAPI Routes for Multi-Cloud Sovereign HSM Remote Quorum & Zeroization Protocol.
"""

from fastapi import APIRouter
from pydantic import BaseModel
from app.services.security.sovereign_hsm_quorum import sovereign_hsm_engine

router = APIRouter(prefix="/api/security/sovereign-hsm", tags=["Sovereign HSM Quorum & Zeroization"])


class ZeroizeRequest(BaseModel):
    operator: str = "CISO-SEC-OPERATOR"


@router.get("/nodes")
async def list_hsm_nodes():
    """List sovereign HSM nodes and threshold shard allocations."""
    return sovereign_hsm_engine.list_nodes()


@router.get("/metrics")
async def get_hsm_metrics():
    """Get multi-cloud HSM quorum status, FIPS compliance levels, and zeroization SLA."""
    return sovereign_hsm_engine.get_metrics()


@router.post("/zeroize")
async def trigger_zeroization(payload: ZeroizeRequest):
    """Trigger emergency cryptographic zeroization panic wipe across all sovereign HSMs."""
    return sovereign_hsm_engine.execute_zeroization_panic_wipe(operator=payload.operator)
