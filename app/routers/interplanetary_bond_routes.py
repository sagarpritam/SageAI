from fastapi import APIRouter
from pydantic import BaseModel, Field
from typing import Dict, Any, List, Optional
from app.services.finance.interplanetary_bond_clearing import InterplanetaryBondClearingService

router = APIRouter(prefix="/api/finance/interplanetary-bond", tags=["Interplanetary Sovereign Bond Clearinghouse"])
service = InterplanetaryBondClearingService()


class IssueCDSRequest(BaseModel):
    tranche_id: Optional[str] = Field("bond-tranche-luna-01", description="Sovereign Bond Tranche ID")
    notional_usd: Optional[float] = Field(250000000.0, description="Insured notional volume in USD")
    spread_bps: Optional[float] = Field(18.5, description="Credit default swap spread in basis points")


@router.get("/summary")
def get_summary() -> Dict[str, Any]:
    return service.get_summary()


@router.get("/tranches")
def list_tranches() -> List[Dict[str, Any]]:
    return service.list_tranches()


@router.post("/issue-cds")
def issue_cds(payload: IssueCDSRequest) -> Dict[str, Any]:
    return service.issue_cds(
        tranche_id=payload.tranche_id or "bond-tranche-luna-01",
        notional_usd=payload.notional_usd if payload.notional_usd is not None else 250000000.0,
        spread_bps=payload.spread_bps if payload.spread_bps is not None else 18.5,
    )
