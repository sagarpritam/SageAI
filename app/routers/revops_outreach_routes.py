"""
FastAPI Router for RevOps & Enterprise CISO Outreach Campaigns.
"""

from typing import Optional
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.services.outreach_service import get_outreach_service

router = APIRouter(
    prefix="/api/revops",
    tags=["RevOps & Enterprise CISO Outreach"],
)


class GenerateInviteRequest(BaseModel):
    lead_id: str = Field(..., description="ID of the target enterprise CISO lead")


class DispatchInviteRequest(BaseModel):
    lead_id: str = Field(..., description="ID of the lead to dispatch email and wizard token to")


@router.get("/campaigns")
async def list_campaigns():
    """List active RevOps outreach campaigns and sequences."""
    svc = get_outreach_service()
    return {"campaigns": svc.get_campaigns()}


@router.get("/leads")
async def list_leads(campaign_id: Optional[str] = None):
    """List targeted enterprise CISO leads."""
    svc = get_outreach_service()
    return {"leads": svc.get_leads(campaign_id=campaign_id)}


@router.post("/generate-invite")
async def generate_invite_route(request: GenerateInviteRequest):
    """Generate personalized CISO pilot invitation with DNS challenge and onboarding URL."""
    svc = get_outreach_service()
    try:
        return svc.generate_pilot_invitation(lead_id=request.lead_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.post("/dispatch")
async def dispatch_invite_route(request: DispatchInviteRequest):
    """Dispatch automated personalized pilot invitation to CISO lead."""
    svc = get_outreach_service()
    try:
        return svc.dispatch_invitation(lead_id=request.lead_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.get("/metrics")
async def get_revops_metrics_route():
    """Return aggregate RevOps and CISO outreach campaign pipeline telemetry."""
    svc = get_outreach_service()
    return svc.get_revops_metrics()

