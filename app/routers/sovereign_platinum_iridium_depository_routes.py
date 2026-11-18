from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional
from app.services.finance.sovereign_platinum_iridium_depository_clearing import SovereignPlatinumIridiumDepositoryService

router = APIRouter(prefix="/api/finance/sovereign-platinum-iridium-depository", tags=["Sovereign Platinum Iridium Depository"])
service = SovereignPlatinumIridiumDepositoryService()


class SettleCatalystRequest(BaseModel):
    vault_id: Optional[str] = "pgm-vault-zurich-freeport-01"
    settlement_usd: Optional[float] = 72000000.0
    iridium_oz: Optional[float] = 300.0
    platinum_oz: Optional[float] = 1200.0


@router.get("/summary")
def get_summary():
    return service.get_summary()


@router.get("/vaults")
def get_vaults():
    return service.list_vaults()


@router.post("/settle-catalyst")
def settle_catalyst(req: SettleCatalystRequest):
    return service.settle_catalyst(
        vault_id=req.vault_id or "pgm-vault-zurich-freeport-01",
        settlement_usd=req.settlement_usd if req.settlement_usd is not None else 72000000.0,
        iridium_oz=req.iridium_oz if req.iridium_oz is not None else 300.0,
        platinum_oz=req.platinum_oz if req.platinum_oz is not None else 1200.0,
    )
