from fastapi import APIRouter
from pydantic import BaseModel
from typing import Dict, Any, List, Optional
from app.services.finance.baryon_asymmetry_dao import baryon_asymmetry_service

router = APIRouter(prefix="/api/finance/baryon-asymmetry-dao", tags=["Baryon Asymmetry DAO"])

class StakeBaryonRequest(BaseModel):
    vault_id: str = "BAID-VAULT-THERMAL-LEPTOGENESIS"
    stake_volume_quadrillion_usd: Optional[float] = 20.0

@router.get("/summary")
def get_summary() -> Dict[str, Any]:
    return baryon_asymmetry_service.get_summary()

@router.get("/vaults")
def get_vaults() -> List[Dict[str, Any]]:
    return baryon_asymmetry_service.get_vaults()

@router.post("/stake")
def stake(req: StakeBaryonRequest) -> Dict[str, Any]:
    return baryon_asymmetry_service.stake(
        vault_id=req.vault_id,
        stake_volume_quadrillion_usd=req.stake_volume_quadrillion_usd or 20.0
    )
