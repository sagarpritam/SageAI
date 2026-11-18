from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional
from app.services.finance.cbdc_liquidity_bridge import cbdc_liquidity_bridge

router = APIRouter(prefix="/api/finance/cbdc-liquidity", tags=["CBDC Liquidity Bridge"])

class SettleTransferRequest(BaseModel):
    corridor_id: Optional[str] = "corridor-usd-fednow-eur"
    transfer_amount_usd: Optional[float] = 50000000.0

@router.get("/summary")
def get_bridge_summary():
    return cbdc_liquidity_bridge.get_bridge_summary()

@router.get("/corridors")
def get_corridors():
    return cbdc_liquidity_bridge.get_corridors()

@router.post("/settle-transfer")
def settle_transfer(payload: SettleTransferRequest):
    return cbdc_liquidity_bridge.settle_atomic_transfer(
        corridor_id=payload.corridor_id or "corridor-usd-fednow-eur",
        transfer_amount_usd=payload.transfer_amount_usd if payload.transfer_amount_usd is not None else 50000000.0
    )
