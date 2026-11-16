"""
FastAPI Router for SageAI Autonomous Red Team Simulation Campaign Engine.
Exposes adversary attack scenario listings, resilience metrics, and dynamic penetration execution.
"""

from typing import Any, Dict, Optional
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.services.simulation.redteam_pop_campaign import (
    redteam_pop_campaign_service,
)

router = APIRouter(
    prefix="/api/simulation/redteam-pop",
    tags=["Autonomous Red Team POP Penetration Drills"],
)


class LaunchScenarioRequest(BaseModel):
    scenario_id: str = Field(..., description="ID of red team scenario to launch (e.g. SCENARIO-STUFFING-01)")
    pop_id: Optional[str] = Field(None, description="Optional target POP override (e.g. POP-US-EAST)")


@router.get("/scenarios")
async def list_scenarios() -> Dict[str, Any]:
    """Retrieve all configured red team penetration scenarios and target POPs."""
    try:
        scenarios = redteam_pop_campaign_service.list_scenarios()
        return {"scenarios": scenarios, "total": len(scenarios)}
    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"Failed to list red team scenarios: {str(e)}"
        )


@router.get("/metrics")
async def get_metrics() -> Dict[str, Any]:
    """Retrieve red team defense resilience metrics, mean containment latency, and SLA compliance."""
    try:
        return redteam_pop_campaign_service.get_metrics()
    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"Failed to fetch red team metrics: {str(e)}"
        )


@router.post("/launch")
async def launch_scenario(payload: LaunchScenarioRequest) -> Dict[str, Any]:
    """Execute a targeted red team penetration scenario against an Anycast POP."""
    try:
        return redteam_pop_campaign_service.launch_scenario(
            scenario_id=payload.scenario_id, pop_id=payload.pop_id
        )
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"Failed to launch scenario: {str(e)}"
        )


@router.post("/launch-all")
async def launch_all() -> Dict[str, Any]:
    """Execute all 4 red team adversary penetration scenarios in parallel simulation."""
    try:
        return redteam_pop_campaign_service.launch_all_campaigns()
    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"Failed to launch all scenarios: {str(e)}"
        )
