"""
FastAPI Router for SageAI Customer-Facing Whitelabel Enterprise Tenant Portal.
Provides CISO self-service dashboard, AST patch approval, and emergency SOC escalation.
"""

from typing import Any, Dict
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.services.portal.whitelabel_tenant_portal import whitelabel_tenant_portal

router = APIRouter(
    prefix="/api/portal/tenant",
    tags=["Whitelabel Enterprise Tenant Portal"],
)


class ApprovePatchRequest(BaseModel):
    patch_id: str = Field(..., description="ID of the AST AutoFix patch to approve")


class EscalateSocRequest(BaseModel):
    incident_type: str = Field(..., description="Type of security incident")
    description: str = Field(..., description="Incident details and impact")


@router.get("/{tenant_id}/dashboard")
async def get_tenant_dashboard(tenant_id: str) -> Dict[str, Any]:
    """Retrieve CISO self-service portal dashboard for specified tenant."""
    try:
        portal = whitelabel_tenant_portal.get_portal_dashboard(tenant_id)
        return {
            "status": "PORTAL_LOADED",
            "dashboard": portal,
        }
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to load portal: {str(e)}")


@router.post("/{tenant_id}/approve-patch")
async def approve_patch(tenant_id: str, req: ApprovePatchRequest) -> Dict[str, Any]:
    """Approve a synthesized AST AutoFix patch and deploy it to production."""
    try:
        res = whitelabel_tenant_portal.approve_ast_patch(tenant_id, req.patch_id)
        return {
            "status": "PATCH_APPROVED",
            "details": res,
            "message": f"AST Patch {req.patch_id} approved by CISO and deployed to kernel.",
        }
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to approve patch: {str(e)}")


@router.post("/{tenant_id}/escalate-soc")
async def escalate_incident_to_soc(tenant_id: str, req: EscalateSocRequest) -> Dict[str, Any]:
    """1-Click emergency Tier-3 SOC escalation from customer portal."""
    try:
        res = whitelabel_tenant_portal.escalate_to_soc(
            tenant_id=tenant_id,
            incident_type=req.incident_type,
            description=req.description,
        )
        return {
            "status": "SOC_ESCALATED",
            "escalation": res,
            "message": f"Emergency War Room engaged for {tenant_id} (Escalation ID: {res['escalation_id']}).",
        }
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to escalate to SOC: {str(e)}")
