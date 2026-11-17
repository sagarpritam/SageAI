"""FastAPI Router for Autonomous Kernel eBPF Zero-Trust Microsegmentation & WireGuard mTLS Mesh."""

from typing import Any, Dict, List, Optional
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.services.security.ebpf_microsegmentation_mesh import ebpf_mesh_service

router = APIRouter(prefix="/api/security/ebpf-mesh", tags=["eBPF Microsegmentation Mesh"])


class IsolatePodRequest(BaseModel):
    pod_id: str = Field(..., description="Target pod identifier to clamp into kernel quarantine")
    reason: Optional[str] = Field("LATERAL_MOVEMENT_SUSPECTED", description="Security audit justification")


@router.get("/workloads", response_model=List[Dict[str, Any]])
async def get_workloads():
    """Returns all monitored Kubernetes workload pods with SPIFFE IDs, cgroups, and WireGuard links."""
    return ebpf_mesh_service.get_workloads()


@router.get("/metrics", response_model=Dict[str, Any])
async def get_metrics():
    """Returns kernel eBPF microsegmentation metrics, packet overhead, and attestation rates."""
    return ebpf_mesh_service.get_metrics()


@router.post("/isolate")
async def isolate_pod(req: IsolatePodRequest):
    """Enforces kernel cgroup reject-all eBPF filter on compromised pod."""
    receipt = ebpf_mesh_service.isolate_pod(pod_id=req.pod_id, reason=req.reason or "LATERAL_MOVEMENT_SUSPECTED")
    return {"status": "SUCCESS", "receipt": receipt}
