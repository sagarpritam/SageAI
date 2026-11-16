"""
FastAPI Router for SageAI Automated eBPF Kernel Policy Generator.
Exposes endpoints to list kernel policies, synthesize new XDP C filters from AST diffs,
and attach compiled bytecode to Linux network interfaces.
"""

from typing import Any, Dict, List, Optional
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.services.network.ebpf_policy_generator import ebpf_policy_generator

router = APIRouter(
    prefix="/api/network/ebpf-policies",
    tags=["eBPF Kernel Policy Generator"],
)


class SynthesizePolicyRequest(BaseModel):
    diff_text: str = Field(..., description="AST AutoFix unified diff or code patch text")
    target_endpoint: str = Field(..., description="Target protected API endpoint or route")
    vector_type: str = Field(default="GENERIC_INGRESS_TAMPER", description="Threat or vulnerability vector type")
    target_interface: str = Field(default="eth0", description="Target Linux network interface")


class AttachPolicyRequest(BaseModel):
    policy_id: str = Field(..., description="Unique ID of the synthesized eBPF policy")


@router.get("/list")
async def list_ebpf_policies() -> Dict[str, Any]:
    """Retrieve all active and synthesized eBPF kernel policies."""
    try:
        policies = ebpf_policy_generator.list_policies()
        return {
            "total_policies": len(policies),
            "policies": policies,
            "kernel_hook_mode": "XDP_INGRESS_ZERO_COPY",
            "bpf_verifier_enforcement": "STRICT_JIT",
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to list eBPF policies: {str(e)}")


@router.post("/synthesize")
async def synthesize_ebpf_policy(req: SynthesizePolicyRequest) -> Dict[str, Any]:
    """Auto-synthesize production-grade C/eBPF XDP filter from AST diff."""
    try:
        policy = ebpf_policy_generator.synthesize_policy_from_ast_diff(
            diff_text=req.diff_text,
            target_endpoint=req.target_endpoint,
            vector_type=req.vector_type,
            target_interface=req.target_interface,
        )
        return {
            "status": "SYNTHESIZED",
            "policy": policy,
            "message": f"Successfully synthesized and verified eBPF policy {policy['policy_id']}",
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to synthesize eBPF policy: {str(e)}")


@router.post("/attach")
async def attach_ebpf_policy(req: AttachPolicyRequest) -> Dict[str, Any]:
    """Attach synthesized eBPF bytecode to the target Linux network interface."""
    try:
        policy = ebpf_policy_generator.attach_policy(req.policy_id)
        return {
            "status": "ATTACHED",
            "policy": policy,
            "message": f"Policy {req.policy_id} attached to {policy.get('target_interface', 'eth0')} with XDP_DROP hook",
        }
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to attach eBPF policy: {str(e)}")
