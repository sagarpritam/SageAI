from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional
from app.services.finance.sovereign_fx_carry import sovereign_fx_carry

router = APIRouter(prefix="/api/finance/sovereign-fx", tags=["Sovereign FX Carry Syndicate"])

class RebalanceRequest(BaseModel):
    position_id: Optional[str] = "pos-carry-usd-jpy"

@router.get("/summary")
def get_pool_summary():
    return sovereign_fx_carry.get_pool_summary()

@router.get("/positions")
def get_positions():
    return sovereign_fx_carry.get_positions()

@router.post("/rebalance-pool")
def rebalance_fx_pool(payload: RebalanceRequest):
    return sovereign_fx_carry.rebalance_fx_pool(
        position_id=payload.position_id or "pos-carry-usd-jpy"
    )
