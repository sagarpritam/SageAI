from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional
from app.services.finance.carbon_credit_exchange import carbon_credit_exchange

router = APIRouter(prefix="/api/finance/carbon-credit-exchange", tags=["Carbon Credit Exchange"])

class RetireCreditsRequest(BaseModel):
    tranche_id: Optional[str] = "carb-tranche-nordic-hydro"
    tons: Optional[int] = 2500

@router.get("/summary")
def get_pool_summary():
    return carbon_credit_exchange.get_pool_summary()

@router.get("/credits")
def get_credit_tranches():
    return carbon_credit_exchange.get_credit_tranches()

@router.post("/retire-credits")
def retire_credits(payload: RetireCreditsRequest):
    return carbon_credit_exchange.retire_carbon_credits(
        tranche_id=payload.tranche_id or "carb-tranche-nordic-hydro",
        tons=payload.tons if payload.tons is not None else 2500
    )