"""
FastAPI Router for SageAI Autonomous Multi-Region Disaster Simulation Drill Engine.
Exposes chaos engineering drill status, multi-region BGP flap launch, and Anycast route recovery.
"""

from typing import Any, Dict, List, Optional
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.services.infrastructure.disaster_simulation_drill import (
    disaster_simulation_drill,
)

router = APIRouter(
    prefix="/api/infrastructure/disaster-drill",
    tags=["Multi-Region Disaster Simulation Drill"],
)


class LaunchDrillRequest(BaseModel):
    scenario: Optional[str] = Field(
        None,
        description="Chaos simulation scenario description",
    )
    saturated_load_gbps: Optional[float] = Field(
        2.4,
        description="Synthetic transit load in Gbps (default: 2.4 Gbps)",
    )
    packet_rate_pps: Optional[int] = Field(
        450000,
        description="Synthetic packet rate in pps (default: 450,000 pps)",
    )
    affected_pops: Optional[List[str]] = Field(
        None,
        description="Target POP IDs for simultaneous flapping (e.g. ['POP-EU-WEST', 'POP-GOV-WEST'])",
    )


class RecoverDrillRequest(BaseModel):
    drill_id: Optional[str] = Field(None, description="Drill ID to recover")


@router.get("/status")
async def get_drill_status() -> Dict[str, Any]:
    """Retrieve current chaos drill state, active drill telemetry, and historical runs."""
    try:
        return disaster_simulation_drill.get_drill_status()
    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"Failed to fetch disaster drill status: {str(e)}"
        )


@router.post("/launch")
async def launch_drill(payload: Optional[LaunchDrillRequest] = None) -> Dict[str, Any]:
    """
    Launch simultaneous multi-region BGP flapping drill across Frankfurt and GovCloud
    under saturated load, verifying sub-45ms convergence and zero-packet-loss drain to standby.
    """
    try:
        req = payload or LaunchDrillRequest()
        return disaster_simulation_drill.launch_chaos_drill(
            scenario=req.scenario,
            saturated_load_gbps=req.saturated_load_gbps or 2.4,
            packet_rate_pps=req.packet_rate_pps or 450000,
            affected_pops=req.affected_pops,
        )
    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"Failed to launch disaster drill: {str(e)}"
        )


@router.post("/recover")
async def recover_drill(payload: Optional[RecoverDrillRequest] = None) -> Dict[str, Any]:
    """
    Recover from active disaster drill, restore primary BGP announcements,
    re-sync Anycast routing mesh, and log cryptographic recovery seal.
    """
    try:
        drill_id = payload.drill_id if payload else None
        return disaster_simulation_drill.recover_chaos_drill(drill_id=drill_id)
    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"Failed to recover disaster drill: {str(e)}"
        )
