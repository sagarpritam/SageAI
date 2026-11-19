from fastapi import APIRouter
from pydantic import BaseModel
from typing import Dict, Any, List, Optional
from app.services.finance.cosmic_reionization_21cm_dao import cosmic_reionization_service

router = APIRouter(prefix="/api/finance/cosmic-reionization-21cm", tags=["Cosmic Reionization 21cm DAO"])

class StakeReionizationRequest(BaseModel):
    vault_id: str = "CR21-VAULT-WOUTHUYSEN-FIELD"
    stake_volume_quadrillion_usd: Optional[float] = 22.0

@router.get("/summary")
def get_summary() -> Dict[str, Any]:
    return cosmic_reionization_service.get_summary()

@router.get("/vaults")
def get_vaults() -> List[Dict[str, Any]]:
    return cosmic_reionization_service.get_vaults()

@router.post("/stake")
def stake(req: StakeReionizationRequest) -> Dict[str, Any]:
    return cosmic_reionization_service.stake(
        vault_id=req.vault_id,
        stake_volume_quadrillion_usd=req.stake_volume_quadrillion_usd or 22.0
    )
