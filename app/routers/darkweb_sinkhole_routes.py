"""
FastAPI Router for SageAI Dark Web Sinkhole Campaign & Adversary De-Masking Engine.
Exposes honeypot deployment, adversary de-masking interception, and actor dossiers.
"""

from typing import Any, Dict, List, Optional
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.services.intelligence.darkweb_sinkhole_engine import darkweb_sinkhole_engine

router = APIRouter(
    prefix="/api/intelligence/sinkhole",
    tags=["Dark Web Sinkhole & Adversary De-Masking"],
)


class DeployBaitRequest(BaseModel):
    domain: str = Field(..., description="Enterprise domain to protect")
    bait_type: str = Field(..., description="Type of canary bait token")
    underground_channel: str = Field(..., description="Target underground forum or darknet channel")


class TriggerInterceptRequest(BaseModel):
    campaign_id: str = Field(..., description="ID of sinkhole campaign")
    simulated_ip: Optional[str] = Field(None, description="Optional adversary origin IP to de-mask")


@router.get("/summary")
async def get_sinkhole_summary() -> Dict[str, Any]:
    """Retrieve aggregate honeynet and adversary de-masking metrics."""
    try:
        return darkweb_sinkhole_engine.get_sinkhole_summary()
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch sinkhole summary: {str(e)}")


@router.get("/campaigns")
async def list_campaigns(domain: Optional[str] = None) -> List[Dict[str, Any]]:
    """List active dark web sinkhole campaigns, optionally filtered by enterprise domain."""
    try:
        return darkweb_sinkhole_engine.list_campaigns(domain=domain)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to list sinkhole campaigns: {str(e)}")


@router.post("/deploy-bait")
async def deploy_bait(payload: DeployBaitRequest) -> Dict[str, Any]:
    """Synthesize and deploy a canary bait token into an underground channel."""
    try:
        return darkweb_sinkhole_engine.deploy_bait(
            domain=payload.domain,
            bait_type=payload.bait_type,
            underground_channel=payload.underground_channel,
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to deploy canary bait: {str(e)}")


@router.post("/trigger-intercept")
async def trigger_intercept(payload: TriggerInterceptRequest) -> Dict[str, Any]:
    """Record adversary interaction with canary bait, de-mask threat actor, and deploy eBPF drop."""
    try:
        return darkweb_sinkhole_engine.trigger_intercept(
            campaign_id=payload.campaign_id,
            simulated_ip=payload.simulated_ip,
        )
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to trigger intercept: {str(e)}")


@router.get("/actors")
async def list_demasked_actors() -> List[Dict[str, Any]]:
    """Retrieve detailed intelligence dossiers on de-masked adversary groups."""
    try:
        return darkweb_sinkhole_engine.list_demasked_actors()
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to list de-masked actors: {str(e)}")
