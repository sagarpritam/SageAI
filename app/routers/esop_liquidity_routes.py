"""
FastAPI Routes for Automated Secondary Liquidity, 409A Valuation & ESOP Cap Table Portal.
"""

from typing import Optional
from fastapi import APIRouter
from pydantic import BaseModel
from app.services.finance.esop_secondary_liquidity import esop_liquidity_engine

router = APIRouter(prefix="/api/finance/esop-liquidity", tags=["ESOP Secondary Liquidity & 409A"])


class ExerciseTenderRequest(BaseModel):
    grant_id: str = "GRANT-001"
    shares_to_sell: Optional[int] = None


@router.get("/grants")
async def list_esop_grants():
    """List employee equity grants, vesting schedules, and secondary tender eligibility."""
    return esop_liquidity_engine.list_grants()


@router.get("/metrics")
async def get_esop_metrics():
    """Get 409A FMV valuation, cap table pool metrics, and DGCL § 141(f) board consent state."""
    return esop_liquidity_engine.get_metrics()


@router.post("/exercise")
async def exercise_secondary_tender(payload: ExerciseTenderRequest):
    """Execute employee secondary tender-offer liquidity exercise with automated wire settlement."""
    return esop_liquidity_engine.execute_tender_exercise(
        grant_id=payload.grant_id,
        shares_to_sell=payload.shares_to_sell
    )
