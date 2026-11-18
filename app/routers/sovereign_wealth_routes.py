from typing import Any, Dict, List, Optional
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.services.finance.sovereign_wealth_matrix import SovereignWealthMatrixService

router = APIRouter(prefix="/api/finance/sovereign-wealth", tags=["Sovereign Wealth"])
service = SovereignWealthMatrixService()


class RebalancePortfolioRequest(BaseModel):
    allocation_id: str = Field(..., description="Target asset allocation identifier")
    rebalance_amount_usd: Optional[float] = Field(
        3800000000.0, description="Gross rebalancing notional amount in USD"
    )


@router.get("/summary")
def get_swf_summary() -> Dict[str, Any]:
    try:
        return service.get_summary()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/allocations")
def list_swf_allocations() -> List[Dict[str, Any]]:
    try:
        return service.list_allocations()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/rebalance-portfolio")
def rebalance_swf_portfolio(req: RebalancePortfolioRequest) -> Dict[str, Any]:
    try:
        return service.rebalance_portfolio(
            allocation_id=req.allocation_id,
            rebalance_amount_usd=req.rebalance_amount_usd or 3800000000.0,
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
