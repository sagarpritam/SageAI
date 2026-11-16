"""
FastAPI Router for SageAI Automated Continuous Threat Modeling & MITRE D3FEND Alignment Engine.
Serves real-time defensive posture scoring, matrix mappings, and dynamic defense registration.
"""

from typing import Any, Dict
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.services.threat_modeling.d3fend_alignment_engine import d3fend_alignment_engine

router = APIRouter(
    prefix="/api/threat-modeling/d3fend",
    tags=["MITRE D3FEND Threat Modeling & Defensive Matrix"],
)


class EvaluateMitigationRequest(BaseModel):
    attack_technique: str = Field(..., description="MITRE ATT&CK technique ID (e.g. T1552.005)")
    mitigation_name: str = Field(..., description="Name of the deployed mitigation or eBPF policy")
    defensive_category: str = Field(default="Isolate", description="D3FEND defensive category")
    d3fend_id: str = Field(default="D3-NPA", description="D3FEND technique identifier")


@router.get("/posture")
async def get_d3fend_posture() -> Dict[str, Any]:
    """Retrieve continuous defensive posture score, category breakdown, and ATT&CK mappings."""
    try:
        return d3fend_alignment_engine.get_posture_overview()
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch D3FEND posture: {str(e)}")


@router.post("/evaluate")
async def evaluate_mitigation(req: EvaluateMitigationRequest) -> Dict[str, Any]:
    """Dynamically evaluate and map a new defensive component against the D3FEND matrix."""
    try:
        result = d3fend_alignment_engine.evaluate_new_mitigation(
            attack_technique=req.attack_technique,
            mitigation_name=req.mitigation_name,
            defensive_category=req.defensive_category,
            d3fend_id=req.d3fend_id,
        )
        return {
            "status": "MAPPED",
            "evaluation": result,
            "message": f"Mitigation '{req.mitigation_name}' mapped to D3FEND {req.d3fend_id} with audit seal.",
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to evaluate mitigation: {str(e)}")
