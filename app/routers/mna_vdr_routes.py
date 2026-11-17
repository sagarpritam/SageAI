from typing import Any, Dict, List, Optional
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.services.finance.mna_vdr_cleanroom import MnaVdrCleanroomService

router = APIRouter(prefix="/api/finance/mna-vdr", tags=["Finance - Strategic M&A VDR Cleanroom"])
service = MnaVdrCleanroomService()


class SealCleanroomRequest(BaseModel):
    acquirer_id: str = Field(..., description="Target prospective strategic acquirer ID")
    access_level: str = Field("LEVEL_4_FULL_ALGO_AUDIT", description="Confidential clearance tier")
    validity_hours: Optional[int] = Field(48, description="Token validity countdown in hours")


@router.get("/overview", response_model=Dict[str, Any])
def get_mna_overview() -> Dict[str, Any]:
    try:
        return service.get_overview()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/acquirers", response_model=List[Dict[str, Any]])
def get_mna_acquirers() -> List[Dict[str, Any]]:
    try:
        return service.get_acquirers()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/seal-cleanroom", response_model=Dict[str, Any])
def seal_cleanroom_token(req: SealCleanroomRequest) -> Dict[str, Any]:
    try:
        receipt = service.seal_cleanroom_disclosure(
            acquirer_id=req.acquirer_id,
            access_level=req.access_level,
            validity_hours=req.validity_hours if req.validity_hours is not None else 48,
        )
        return receipt
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
