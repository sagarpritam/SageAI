from typing import Any, Dict, List, Optional
from fastapi import APIRouter, HTTPException, Query
from pydantic import BaseModel, Field

from app.services.security.dspm_leak_firewall import DspmLeakFirewallService

router = APIRouter(prefix="/api/security/dspm", tags=["Security - DSPM Leak Firewall"])
service = DspmLeakFirewallService()


class SanitizeRequest(BaseModel):
    source_channel: str = Field(..., description="Target source channel to sanitize")
    finding_id: Optional[str] = Field(None, description="Optional finding ID to quarantine and purge")
    enforce_memory_purge: bool = Field(True, description="Whether to enforce kernel memory buffer zeroing")


@router.get("/metrics", response_model=Dict[str, Any])
def get_dspm_metrics() -> Dict[str, Any]:
    try:
        return service.get_metrics()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/findings", response_model=List[Dict[str, Any]])
def get_dspm_findings(status: Optional[str] = Query(None, description="Filter by finding status")) -> List[Dict[str, Any]]:
    try:
        return service.get_findings(status=status)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/sanitize", response_model=Dict[str, Any])
def sanitize_dspm_source(req: SanitizeRequest) -> Dict[str, Any]:
    try:
        receipt = service.sanitize_and_quarantine(
            source_channel=req.source_channel,
            finding_id=req.finding_id,
            enforce_memory_purge=req.enforce_memory_purge,
        )
        return receipt
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
