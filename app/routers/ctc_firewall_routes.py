from typing import Any, Dict, List
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.services.security.ctc_firewall import CTCFirewallService

router = APIRouter(
    prefix="/api/security/ctc-firewall",
    tags=["CTC Chrono-Firewall (CISO)"],
)

service = CTCFirewallService()


class CollapseInstabilityRequest(BaseModel):
    horizon_id: str = Field(..., description="Target Cauchy horizon ID")
    violation_vector: str = Field(..., description="Chronology violation vector classification")
    backreaction_joules: float = Field(..., gt=0, description="Divergent backreaction energy in Joules")


@router.get("/status", response_model=Dict[str, Any])
async def get_firewall_status() -> Dict[str, Any]:
    try:
        return service.get_firewall_posture()
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))


@router.get("/horizons", response_model=List[Dict[str, Any]])
async def get_horizon_nodes() -> List[Dict[str, Any]]:
    try:
        return service.get_horizon_nodes()
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))


@router.post("/collapse", response_model=Dict[str, Any])
async def collapse_cauchy_instability(req: CollapseInstabilityRequest) -> Dict[str, Any]:
    try:
        return service.collapse_cauchy_instability(
            horizon_id=req.horizon_id,
            violation_vector=req.violation_vector,
            backreaction_joules=req.backreaction_joules,
        )
    except ValueError as val_err:
        raise HTTPException(status_code=400, detail=str(val_err))
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))
