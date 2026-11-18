from typing import Any, Dict, List
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.services.finance.trans_galactic_wealth_fund import TransGalacticWealthFundService

router = APIRouter(
    prefix="/api/finance/trans-galactic-wealth-fund",
    tags=["Trans-Galactic Wealth Fund (CFO)"],
)

service = TransGalacticWealthFundService()


class RebalanceTrancheRequest(BaseModel):
    target_tranche_id: str = Field(..., description="Target sovereign tranche ID")
    rebalance_capital_quadrillion_usd: float = Field(
        ..., gt=0, description="Capital allocation to deploy in quadrillion USD"
    )


@router.get("/summary", response_model=Dict[str, Any])
async def get_fund_summary() -> Dict[str, Any]:
    try:
        return service.get_fund_summary()
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))


@router.get("/tranches", response_model=List[Dict[str, Any]])
async def get_sovereign_tranches() -> List[Dict[str, Any]]:
    try:
        return service.get_sovereign_tranches()
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))


@router.post("/rebalance", response_model=Dict[str, Any])
async def rebalance_sovereign_tranche(req: RebalanceTrancheRequest) -> Dict[str, Any]:
    try:
        return service.rebalance_sovereign_tranche(
            target_tranche_id=req.target_tranche_id,
            rebalance_capital_quadrillion_usd=req.rebalance_capital_quadrillion_usd,
        )
    except ValueError as val_err:
        raise HTTPException(status_code=400, detail=str(val_err))
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))
