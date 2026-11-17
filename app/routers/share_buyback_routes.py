"""
FastAPI Router for Programmatic Share Buyback, Treasury Liquidity Yield & Capital Return Optimization Engine
"""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from typing import Any, Dict, List, Optional
from app.services.finance.programmatic_share_buyback import share_buyback_service

router = APIRouter(prefix="/api/finance/share-buyback", tags=["share-buyback"])


class ExecuteTrancheRequest(BaseModel):
    order_id: str = Field(..., description="Target share buyback order identifier to execute")
    amount_usd: Optional[float] = Field(None, description="Optional custom amount to repurchase")


@router.get("/summary")
async def get_buyback_summary() -> Dict[str, Any]:
    """Retrieve share buyback facility capacity, retired shares, and SEC Rule 10b-18 status."""
    return share_buyback_service.get_summary()


@router.get("/orders")
async def get_buyback_orders() -> List[Dict[str, Any]]:
    """Retrieve list of scheduled and filled institutional share repurchase tranches."""
    return share_buyback_service.get_orders()


@router.post("/execute-tranche")
async def execute_buyback_tranche(req: ExecuteTrancheRequest) -> Dict[str, Any]:
    """Execute programmatic VWAP limit order, cancel shares, and update cap table."""
    try:
        return share_buyback_service.execute_tranche(order_id=req.order_id, amount_usd=req.amount_usd)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
