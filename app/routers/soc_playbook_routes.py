"""
FastAPI Router for Automated SOC Incident Response Playbooks,
Dynamic eBPF Packet-Filter Tuning, and CISO Emergency Kill-Switch Levers.
"""

from typing import Any, Dict, List, Optional
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.services.soc.soc_playbook_engine import soc_playbook_engine

router = APIRouter(
    prefix="/api/soc/playbooks",
    tags=["Automated SOC Playbooks & Dynamic eBPF Tuning"],
)


class ExecutePlaybookRequest(BaseModel):
    playbook_id: str = Field(..., description="ID of the playbook to execute (e.g. 'PB-RANSOMWARE-CONTAINMENT')")
    target_environment: Optional[str] = Field(
        default="staging-dual-cloud",
        description="Target infrastructure tier or cluster",
    )
    parameters: Optional[Dict[str, Any]] = Field(
        default={},
        description="Dynamic parameters for playbook execution",
    )
    operator_role: Optional[str] = Field(
        default="ciso",
        description="Operator role executing the action",
    )


class TuneEbpfRequest(BaseModel):
    xdp_mode: Optional[str] = Field(
        None,
        description="Kernel XDP mode: NATIVE_DRIVER, SKB_GENERIC, or OFFLOAD_NIC",
    )
    drop_action: Optional[str] = Field(
        None,
        description="XDP action: XDP_DROP, XDP_TX, XDP_REDIRECT, or XDP_PASS",
    )
    ring_buffer_size_mb: Optional[int] = Field(
        None,
        ge=16,
        le=256,
        description="eBPF ring buffer size in Megabytes (16 - 256)",
    )
    blocked_cidrs: Optional[List[str]] = Field(
        None,
        description="List of IP CIDR subnets to quarantine at kernel level",
    )
    blocked_ports: Optional[List[int]] = Field(
        None,
        description="List of destination ports to block",
    )
    tuned_by: Optional[str] = Field(
        default="ciso",
        description="Operator responsible for tuning the kernel filter",
    )


class KillswitchTriggerRequest(BaseModel):
    killswitch_id: str = Field(
        ...,
        description="Emergency killswitch ID (e.g. 'KS-INGRESS-SEVER')",
    )
    action: str = Field(
        ...,
        description="'ENGAGE' to activate killswitch or 'DISARM' to restore normal state",
    )
    operator_name: str = Field(
        ...,
        description="Name of the authorizing security officer",
    )
    operator_role: str = Field(
        default="ciso",
        description="Security role (must be ciso, secops_lead, or vp_security)",
    )
    reason: str = Field(
        ...,
        description="Incident rationale or operational context for emergency action",
    )


@router.get("/list")
async def list_soc_playbooks():
    """List all available automated SOC incident response playbooks."""
    playbooks = soc_playbook_engine.list_playbooks()
    return {"playbooks": playbooks, "total_count": len(playbooks)}


@router.post("/execute")
async def execute_soc_playbook(payload: ExecutePlaybookRequest):
    """
    Execute an automated SOC playbook with multi-stage containment and Merkle audit sealing.
    """
    try:
        result = await soc_playbook_engine.execute_playbook(
            playbook_id=payload.playbook_id,
            target_environment=payload.target_environment or "staging-dual-cloud",
            parameters=payload.parameters or {},
            operator_role=payload.operator_role or "ciso",
        )
        return result
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Playbook execution failed: {str(e)}")


@router.get("/history")
async def get_soc_playbook_history():
    """Retrieve history of all executed SOC playbooks."""
    return {"history": soc_playbook_engine.get_execution_history()}


@router.get("/ebpf/tuning")
async def get_ebpf_tuning_status():
    """Get current dynamic eBPF XDP packet-filter tuning parameters and kernel telemetry."""
    return soc_playbook_engine.get_ebpf_tuning()


@router.post("/ebpf/tune")
async def tune_ebpf_packet_filter(payload: TuneEbpfRequest):
    """
    Dynamically tune kernel-space eBPF XDP filter maps (CIDRs, ports, ring buffer size).
    """
    try:
        updated = soc_playbook_engine.tune_ebpf_filter(
            xdp_mode=payload.xdp_mode,
            drop_action=payload.drop_action,
            ring_buffer_size_mb=payload.ring_buffer_size_mb,
            blocked_cidrs=payload.blocked_cidrs,
            blocked_ports=payload.blocked_ports,
            tuned_by=payload.tuned_by or "ciso",
        )
        return updated
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"eBPF tuning failed: {str(e)}")


@router.get("/killswitch/status")
async def get_killswitches_status():
    """Get operational status of all 4 emergency CISO kill-switches."""
    return {"killswitches": soc_playbook_engine.get_killswitches_status()}


@router.post("/killswitch/trigger")
async def trigger_emergency_killswitch(payload: KillswitchTriggerRequest):
    """
    Engage or disarm an emergency operational killswitch lever with CISO authorization check.
    """
    try:
        cert = soc_playbook_engine.trigger_killswitch(
            killswitch_id=payload.killswitch_id,
            action=payload.action,
            operator_name=payload.operator_name,
            operator_role=payload.operator_role,
            reason=payload.reason,
        )
        return cert
    except PermissionError as e:
        raise HTTPException(status_code=403, detail=str(e))
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Killswitch operation failed: {str(e)}")
