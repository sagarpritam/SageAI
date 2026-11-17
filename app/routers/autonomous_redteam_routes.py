from typing import Any, Dict, List, Optional
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.services.security.autonomous_redteam_swarm import AutonomousRedteamSwarmService

router = APIRouter(prefix="/api/security/autonomous-redteam", tags=["Security - Autonomous Redteam Swarm"])
service = AutonomousRedteamSwarmService()


class LaunchDrillRequest(BaseModel):
    target_component: str = Field("LLM-Inference-Engine", description="Target component under stress drill")
    attack_vector: str = Field("ZERO_WIDTH_TOKEN_INJECTION", description="Adversarial attack vector")
    intensity_level: Optional[str] = Field("HYPERSCALE_SWARM", description="Drill attack intensity")


@router.get("/metrics", response_model=Dict[str, Any])
def get_redteam_metrics() -> Dict[str, Any]:
    try:
        return service.get_metrics()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/campaigns", response_model=List[Dict[str, Any]])
def get_redteam_campaigns() -> List[Dict[str, Any]]:
    try:
        return service.get_campaigns()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/launch-drill", response_model=Dict[str, Any])
def launch_redteam_drill(req: LaunchDrillRequest) -> Dict[str, Any]:
    try:
        receipt = service.launch_drill(
            target_component=req.target_component,
            attack_vector=req.attack_vector,
            intensity_level=req.intensity_level if req.intensity_level else "HYPERSCALE_SWARM",
        )
        return receipt
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
