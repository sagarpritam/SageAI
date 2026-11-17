"""
FastAPI Router for Decentralized Sovereign Enterprise Bond Syndicate, Smart Debt Issuance & Yield Curve Engine
"""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from typing import Any, Dict, List, Optional
from app.services.finance.sovereign_bond_syndicate import sovereign_bond_service

router = APIRouter(prefix="/api/finance/sovereign-bond", tags=["sovereign-bond"])


class IssueTrancheRequest(BaseModel):
    tranche_id: str = Field(..., description="Target debt tranche identifier to issue and settle")
    amount_usd: Optional[float] = Field(None, description="Optional custom amount to issue")


@router.get("/portfolio")
async def get_bond_portfolio() -> Dict[str, Any]:
    """Retrieve debt authorization capacity, composite yield curve, and covenant compliance."""
    return sovereign_bond_service.get_portfolio()


@router.get("/tranches")
async def get_bond_tranches() -> List[Dict[str, Any]]:
    """Retrieve list of senior secured, mezzanine, and sovereign credit debt tranches."""
    return sovereign_bond_service.get_tranches()


@router.post("/issue-tranche")
async def issue_bond_tranche(req: IssueTrancheRequest) -> Dict[str, Any]:
    """Execute programmatic bond issuance, DTC/Euroclear clearing, and Fedwire settlement."""
    try:
        return sovereign_bond_service.issue_tranche(tranche_id=req.tranche_id, amount_usd=req.amount_usd)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
