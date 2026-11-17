from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional
from app.services.finance.synthetic_ipo_auction import synthetic_ipo_auction

router = APIRouter(prefix="/api/finance/synthetic-ipo", tags=["Synthetic IPO Dutch Auction"])

class ClearAuctionRequest(BaseModel):
    clearing_price: Optional[float] = 34.50

@router.get("/market")
def get_market_summary():
    return synthetic_ipo_auction.get_market_summary()

@router.get("/bids")
def get_bids():
    return synthetic_ipo_auction.get_bids()

@router.post("/clear-auction")
def clear_dutch_auction(payload: ClearAuctionRequest):
    return synthetic_ipo_auction.clear_dutch_auction(
        clearing_price=payload.clearing_price or 34.50
    )
