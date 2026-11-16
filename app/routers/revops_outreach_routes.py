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


class DripTouchRequest(BaseModel):
    lead_id: str = Field(..., description="Target lead ID")
    touch_number: int = Field(..., ge=1, le=3, description="Drip touch sequence number (1, 2, or 3)")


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


@router.post("/drip-touch")
async def drip_touch_route(request: DripTouchRequest):
    """Execute an automated multi-touch drip step for a specific enterprise lead."""
    svc = get_outreach_service()
    try:
        return svc.execute_drip_touch(lead_id=request.lead_id, touch_number=request.touch_number)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/run-drip")
async def run_drip_campaign_route():
    """Execute automated batch drip sequence across all qualified enterprise leads."""
    svc = get_outreach_service()
    return svc.run_automated_drip_campaign()


class BatchDispatchRequest(BaseModel):
    sequence_touch: int = Field(default=1, ge=1, le=3, description="Touch number to batch dispatch (1, 2, or 3)")
    channel: str = Field(default="MULTI_CHANNEL_OMNI", description="Transmission channel")


class SignContractRequest(BaseModel):
    signed_by: Optional[str] = Field(default=None, description="Name of the executive signatory")


@router.get("/contract/{lead_id}")
async def get_contract_route(lead_id: str):
    """Generate legally binding Enterprise Pilot SLA Contract for lead."""
    svc = get_outreach_service()
    try:
        return svc.generate_enterprise_sla_contract(lead_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.post("/contract/{lead_id}/sign")
async def sign_contract_route(lead_id: str, request: SignContractRequest):
    """Digitally sign and execute Enterprise Pilot SLA Contract."""
    svc = get_outreach_service()
    try:
        return svc.sign_enterprise_sla_contract(lead_id, signed_by=request.signed_by)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.post("/dispatch-batch")
async def dispatch_batch_route(request: BatchDispatchRequest):
    """Batch dispatch automated outreach touch across all target enterprise leads."""
    svc = get_outreach_service()
    return svc.dispatch_batch_sequence(
        sequence_touch=request.sequence_touch,
        channel=request.channel,
    )


@router.get("/metrics")
async def get_revops_metrics_route():
    """Return aggregate RevOps and CISO outreach campaign pipeline telemetry."""
    svc = get_outreach_service()
    return svc.get_revops_metrics()
