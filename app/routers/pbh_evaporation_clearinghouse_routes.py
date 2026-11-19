from fastapi import APIRouter
from pydantic import BaseModel
from typing import Dict, Any, List
from app.services.finance.pbh_evaporation_clearinghouse import pbh_evaporation_clearinghouse_service

router = APIRouter(prefix="/api/finance/pbh-evaporation-clearinghouse", tags=["PBH Evaporation Clearinghouse"])

class HedgeEvaporationRequest(BaseModel):
    tranche_id: str
    hedge_amount_quadrillion_usd: float = 15.0

@router.get("/summary")
async def get_summary() -> Dict[str, Any]:
    return pbh_evaporation_clearinghouse_service.get_market_summary()

@router.get("/tranches")
async def list_tranches() -> List[Dict[str, Any]]:
    return pbh_evaporation_clearinghouse_service.list_tranches()

@router.post("/hedge")
async def hedge_derivative(req: HedgeEvaporationRequest) -> Dict[str, Any]:
    return pbh_evaporation_clearinghouse_service.hedge_evaporation_derivative(
        tranche_id=req.tranche_id,
        hedge_amount_quadrillion_usd=req.hedge_amount_quadrillion_usd
    )
