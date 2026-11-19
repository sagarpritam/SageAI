from fastapi import APIRouter
from pydantic import BaseModel
from typing import Dict, Any, List
from app.services.finance.nuclear_pasta_dao import nuclear_pasta_dao_service

router = APIRouter(prefix="/api/finance/nuclear-pasta-dao", tags=["Nuclear Pasta DAO"])

class StakePastaRequest(BaseModel):
    phase_id: str
    stake_volume_quadrillion_usd: float = 18.0

@router.get("/summary")
async def get_summary() -> Dict[str, Any]:
    return nuclear_pasta_dao_service.get_dao_summary()

@router.get("/phases")
async def list_phases() -> List[Dict[str, Any]]:
    return nuclear_pasta_dao_service.list_phases()

@router.post("/stake")
async def stake_capital(req: StakePastaRequest) -> Dict[str, Any]:
    return nuclear_pasta_dao_service.stake_compaction_capital(
        phase_id=req.phase_id,
        stake_volume_quadrillion_usd=req.stake_volume_quadrillion_usd
    )
