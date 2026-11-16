"""
FastAPI Router for Autonomous Red Team vs. Blue Team Enterprise War Drills.
Provides endpoints to launch live multi-domain drills, query metrics, inspect AST diffs,
and assert sub-0.20ms WAF clamping across active enterprise accounts.
"""

from typing import Any, Dict, List, Optional
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.services.simulation.redteam_blueteam_orchestrator import (
    war_drill_orchestrator,
)

router = APIRouter(
    prefix="/api/simulation/enterprise-drill",
    tags=["Autonomous Red Team vs Blue Team War Drill"],
)


class LaunchWarDrillRequest(BaseModel):
    target_domain: Optional[str] = Field(
        default="all",
        description="Target domain: 'all' for all 4 enterprise accounts or a specific domain (e.g. 'apex-securities.io')",
    )
    custom_scenario: Optional[str] = Field(
        default="Full-Spectrum APT Sovereign Ingress & AST AutoFix War Drill",
        description="Name or description of the simulated adversarial scenario",
    )
    attacker_ip: Optional[str] = Field(
        default="198.51.100.117",
        description="Simulated adversary IP address",
    )


@router.get("/targets")
async def list_enterprise_targets():
    """List the 4 active enterprise pilot domains configured for automated war drills."""
    return {"targets": war_drill_orchestrator.get_pilot_targets()}


@router.get("/metrics")
async def get_war_drill_metrics():
    """Get global aggregated performance metrics for red-vs-blue simulations."""
    return war_drill_orchestrator.get_drill_metrics()


@router.get("/history")
async def get_war_drill_history():
    """Return historical record of executed red-vs-blue enterprise drills."""
    return {"history": war_drill_orchestrator.get_drill_history()}


@router.post("/launch")
async def launch_war_drill(payload: LaunchWarDrillRequest):
    """
    Launch an autonomous red-vs-blue cyber war drill against the enterprise pilot accounts.
    Executes all 5 stages, validating WAF clamp latency (<=0.20ms) and AST AutoFix compilation.
    """
    try:
        drill_record = await war_drill_orchestrator.execute_drill(
            target_domain=payload.target_domain,
            custom_scenario=payload.custom_scenario,
            attacker_ip=payload.attacker_ip or "198.51.100.117",
        )
        return drill_record
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"Failed to execute autonomous war drill: {str(e)}"
        )
