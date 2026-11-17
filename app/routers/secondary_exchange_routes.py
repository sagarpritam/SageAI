from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional
from app.services.finance.institutional_ats_crossing import institutional_ats_crossing

router = APIRouter(prefix="/api/finance/secondary-exchange", tags=["Institutional ATS Dark Pool"])

class CrossAuctionRequest(BaseModel):
    target_midpoint_price: Optional[float] = 31.25

@router.get("/market")
def get_market_summary():
    return institutional_ats_crossing.get_market_summary()

@router.get("/orders")
def get_order_book():
    return institutional_ats_crossing.get_order_book()

@router.post("/cross-auction")
def execute_cross_auction(payload: CrossAuctionRequest):
    return institutional_ats_crossing.execute_cross_auction(
        target_midpoint_price=payload.target_midpoint_price or 31.25
    )
