"""
FastAPI Router for Continuous SOC 2 Type II, ISO 27001 & FedRAMP High Automated Evidence Auditor
"""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from typing import Any, Dict, List, Optional
from app.services.security.continuous_compliance_auditor import continuous_compliance_service

router = APIRouter(prefix="/api/security/continuous-compliance", tags=["continuous-compliance"])


class CollectEvidenceRequest(BaseModel):
    framework_id: Optional[str] = Field("soc2-type2", description="Compliance framework identifier to collect evidence for")


@router.get("/posture")
async def get_compliance_posture() -> Dict[str, Any]:
    """Retrieve aggregate continuous compliance posture metrics across all frameworks."""
    return continuous_compliance_service.get_posture()


@router.get("/frameworks")
async def get_compliance_frameworks() -> List[Dict[str, Any]]:
    """Retrieve compliance framework statuses across SOC 2, ISO 27001, and FedRAMP."""
    return continuous_compliance_service.get_frameworks()


@router.post("/collect-evidence")
async def collect_compliance_evidence(req: Optional[CollectEvidenceRequest] = None) -> Dict[str, Any]:
    """Trigger automated cryptographic evidence collection and audit room bundle sealing."""
    try:
        fid = req.framework_id if req and req.framework_id else "soc2-type2"
        return continuous_compliance_service.collect_evidence(framework_id=fid)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
