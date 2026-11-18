from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional
from app.services.finance.sovereign_helium3_depository_clearing import SovereignHelium3DepositoryService

router = APIRouter(prefix="/api/finance/sovereign-helium3-depository", tags=["Sovereign Helium-3 Depository"])
service = SovereignHelium3DepositoryService()


class SettleForwardRequest(BaseModel):
    vault_id: Optional[str] = "he3-vault-shackleton-01"
    settlement_usd: Optional[float] = 100000000.0
    he3_kg_allocated: Optional[float] = 10.0


@router.get("/summary")
def get_summary():
    return service.get_summary()


@router.get("/vaults")
def get_vaults():
    return service.list_vaults()


@router.post("/settle-forward")
def settle_forward(req: SettleForwardRequest):
    return service.settle_forward(
        vault_id=req.vault_id or "he3-vault-shackleton-01",
        settlement_usd=req.settlement_usd if req.settlement_usd is not None else 100000000.0,
        he3_kg_allocated=req.he3_kg_allocated if req.he3_kg_allocated is not None else 10.0,
    )
