from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional
from app.services.finance.sovereign_cobalt_nickel_depository_clearing import SovereignCobaltNickelDepositoryService

router = APIRouter(prefix="/api/finance/sovereign-cobalt-nickel-depository", tags=["Sovereign Cobalt Nickel Depository"])
service = SovereignCobaltNickelDepositoryService()


class SettleHedgingRequest(BaseModel):
    vault_id: Optional[str] = "nodule-vault-manzanillo-01"
    settlement_usd: Optional[float] = 65000000.0
    cobalt_tons: Optional[float] = 75.0
    nickel_tons: Optional[float] = 325.0


@router.get("/summary")
def get_summary():
    return service.get_summary()


@router.get("/vaults")
def get_vaults():
    return service.list_vaults()


@router.post("/settle-hedging")
def settle_hedging(req: SettleHedgingRequest):
    return service.settle_hedging(
        vault_id=req.vault_id or "nodule-vault-manzanillo-01",
        settlement_usd=req.settlement_usd if req.settlement_usd is not None else 65000000.0,
        cobalt_tons=req.cobalt_tons if req.cobalt_tons is not None else 75.0,
        nickel_tons=req.nickel_tons if req.nickel_tons is not None else 325.0,
    )
