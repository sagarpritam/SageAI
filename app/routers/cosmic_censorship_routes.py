from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional
from app.services.finance.cosmic_censorship_dao import cosmic_censorship_service

router = APIRouter(prefix="/api/finance/cosmic-censorship-dao", tags=["Cosmic Censorship DAO"])

class CensorshipStakeRequest(BaseModel):
    vault_id: str = "KERR-NEWMAN-EXTREMALITY-SHIELD"
    stake_volume_quadrillion_usd: Optional[float] = 50.0

@router.get("/summary")
def get_cosmic_censorship_summary():
    return cosmic_censorship_service.get_summary()

@router.get("/vaults")
def get_cosmic_censorship_vaults():
    return cosmic_censorship_service.list_vaults()

@router.post("/stake")
def stake_censorship_capital(req: CensorshipStakeRequest):
    return cosmic_censorship_service.stake_censorship_capital(
        vault_id=req.vault_id,
        stake_volume_quadrillion_usd=req.stake_volume_quadrillion_usd or 50.0
    )
