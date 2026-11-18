from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional
from app.services.finance.sovereign_neodymium_depository_clearing import SovereignNeodymiumDepositoryService

router = APIRouter(prefix="/api/finance/sovereign-neodymium-depository", tags=["Sovereign Neodymium Depository"])
service = SovereignNeodymiumDepositoryService()


class SettleOfftakeRequest(BaseModel):
    vault_id: Optional[str] = "ndfeb-depot-rotterdam-01"
    settlement_usd: Optional[float] = 85000000.0
    ndfeb_metric_tons: Optional[float] = 212.5


@router.get("/summary")
def get_summary():
    return service.get_summary()


@router.get("/vaults")
def get_vaults():
    return service.list_vaults()


@router.post("/settle-offtake")
def settle_offtake(req: SettleOfftakeRequest):
    return service.settle_offtake(
        vault_id=req.vault_id or "ndfeb-depot-rotterdam-01",
        settlement_usd=req.settlement_usd if req.settlement_usd is not None else 85000000.0,
        ndfeb_metric_tons=req.ndfeb_metric_tons if req.ndfeb_metric_tons is not None else 212.5,
    )
