from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional
from app.services.finance.sovereign_gold_tokenization_rail import SovereignGoldTokenizationService

router = APIRouter(prefix="/api/finance/sovereign-gold-tokenization", tags=["Sovereign Gold Tokenization"])
service = SovereignGoldTokenizationService()


class SettleDvpRequest(BaseModel):
    vault_id: Optional[str] = "vault-bank-of-england-01"
    settlement_usd: Optional[float] = 125000000.0


@router.get("/summary")
def get_summary():
    return service.get_summary()


@router.get("/vaults")
def get_vaults():
    return service.list_vaults()


@router.post("/settle-dvp")
def settle_dvp(req: SettleDvpRequest):
    return service.settle_dvp(
        vault_id=req.vault_id or "vault-bank-of-england-01",
        settlement_usd=req.settlement_usd if req.settlement_usd is not None else 125000000.0,
    )
