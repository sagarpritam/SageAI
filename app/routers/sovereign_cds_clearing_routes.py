from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional
from app.services.finance.sovereign_cds_clearing import sovereign_cds_clearing

router = APIRouter(prefix="/api/finance/sovereign-cds-clearing", tags=["Sovereign CDS Clearing"])

class RebalanceMarginRequest(BaseModel):
    swap_id: Optional[str] = "cds-g10-sovereign-basket"
    variation_margin_usd: Optional[float] = 15000000.0

@router.get("/summary")
def get_clearing_summary():
    return sovereign_cds_clearing.get_clearing_summary()

@router.get("/swaps")
def get_swaps():
    return sovereign_cds_clearing.get_swaps()

@router.post("/rebalance-margin")
def rebalance_margin(payload: RebalanceMarginRequest):
    return sovereign_cds_clearing.rebalance_cds_margin(
        swap_id=payload.swap_id or "cds-g10-sovereign-basket",
        variation_margin_usd=payload.variation_margin_usd if payload.variation_margin_usd is not None else 15000000.0
    )
