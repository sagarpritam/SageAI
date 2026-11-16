"""
FastAPI Routes for Automated SOC 2 Type II Real-Time Auditor Observation Room.
"""

from fastapi import APIRouter
from pydantic import BaseModel
from app.services.compliance.soc2_auditor_room import soc2_auditor_room_engine

router = APIRouter(prefix="/api/compliance/soc2-auditor", tags=["SOC 2 Auditor Room"])


class IssueAttestationRequest(BaseModel):
    auditor_name: str = "Lead AICPA Attestation Partner"
    firm_name: str = "Grant Thornton & Schellman Global LLP"
    notes: str = "Continuous automated observation indicates 100% adherence to AICPA Trust Services Criteria."


@router.get("/summary")
async def get_auditor_room_summary():
    """Get the AICPA SOC 2 Type II observation room status and overall compliance score."""
    return soc2_auditor_room_engine.get_room_summary()


@router.get("/controls")
async def list_trust_criteria_controls():
    """List 8 AICPA Trust Services Criteria controls with real-time sample counts and hashes."""
    return soc2_auditor_room_engine.get_controls()


@router.get("/evidence-stream")
async def get_realtime_evidence_stream():
    """Retrieve the continuous live stream of verified compliance evidence with Merkle hashes."""
    return soc2_auditor_room_engine.get_evidence_stream()


@router.post("/issue-attestation")
async def issue_soc2_attestation(payload: IssueAttestationRequest):
    """Sign and issue the AICPA SOC 2 Type II Interim Continuous Observation Attestation."""
    return soc2_auditor_room_engine.issue_attestation(
        auditor_name=payload.auditor_name,
        firm_name=payload.firm_name,
        notes=payload.notes,
    )
