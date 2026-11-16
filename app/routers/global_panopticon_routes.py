"""
FastAPI Router for SageAI Global Cyber Threat Intelligence & Dark Web Panopticon Sync.
Provides dark-web surveillance endpoints and predictive eBPF XDP filter synthesis.
"""

from typing import Any, Dict, List, Optional
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.services.intelligence.global_panopticon_cti import global_panopticon_cti

router = APIRouter(
    prefix="/api/intelligence/panopticon",
    tags=["Global CTI & Dark Web Panopticon"],
)


class PredictiveEbpfRequest(BaseModel):
    leak_id: str = Field(..., description="ID of intercepted dark-web threat leak")


@router.get("/summary")
async def get_panopticon_summary() -> Dict[str, Any]:
    """Retrieve global dark-web threat exposure and predictive shield metrics."""
    try:
        return global_panopticon_cti.get_panopticon_summary()
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch panopticon summary: {str(e)}")


@router.get("/leaks")
async def list_darkweb_leaks(domain: Optional[str] = None) -> List[Dict[str, Any]]:
    """List active dark-web exposure findings, optionally filtered by enterprise domain."""
    try:
        return global_panopticon_cti.list_darkweb_leaks(domain=domain)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to list dark-web leaks: {str(e)}")


@router.post("/predictive-ebpf")
async def trigger_predictive_ebpf(payload: PredictiveEbpfRequest) -> Dict[str, Any]:
    """Synthesize and deploy preemptive eBPF XDP filter for intercepted threat leak."""
    try:
        return global_panopticon_cti.trigger_predictive_ebpf_synthesis(leak_id=payload.leak_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to synthesize predictive eBPF filter: {str(e)}")
