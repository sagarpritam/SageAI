"""
FastAPI Router for SageAI Autonomous BGP Anycast Disaster Recovery & Multi-Region Failover Orchestrator.
Exposes POP edge metrics, autonomous failover execution, and route restoration.
"""

from typing import Any, Dict, Optional
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.services.infrastructure.bgp_failover_orchestrator import bgp_failover_orchestrator

router = APIRouter(
    prefix="/api/infrastructure/bgp-failover",
    tags=["BGP Anycast Disaster Recovery Orchestrator"],
)


class FailoverTriggerRequest(BaseModel):
    pop_id: str = Field(..., description="ID of Anycast POP to failover (e.g. POP-US-EAST)")
    reason: Optional[str] = Field("Simulated transit degradation or latency threshold breach", description="Failover trigger reason")


class FailoverRestoreRequest(BaseModel):
    pop_id: str = Field(..., description="ID of Anycast POP to restore (e.g. POP-US-EAST)")


@router.get("/status")
async def get_failover_status() -> Dict[str, Any]:
    """Retrieve multi-region Anycast POP health, BGP states, and convergence SLAs."""
    try:
        return bgp_failover_orchestrator.get_failover_status()
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch Anycast status: {str(e)}")


@router.post("/trigger")
async def trigger_failover(payload: FailoverTriggerRequest) -> Dict[str, Any]:
    """Execute sub-45ms autonomous BGP route withdrawal and swing traffic to hot standby."""
    try:
        return bgp_failover_orchestrator.trigger_autonomous_failover(
            pop_id=payload.pop_id,
            reason=payload.reason or "Simulated transit degradation",
        )
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to execute BGP failover: {str(e)}")


@router.post("/restore")
async def restore_route(payload: FailoverRestoreRequest) -> Dict[str, Any]:
    """Restore primary BGP route announcement after node recovery."""
    try:
        return bgp_failover_orchestrator.restore_anycast_route(pop_id=payload.pop_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to restore BGP route: {str(e)}")
