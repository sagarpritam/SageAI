from typing import Any, Dict, List, Optional
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.services.finance.algorithmic_dividend_pool import AlgorithmicDividendPoolService

router = APIRouter(prefix="/api/finance/algorithmic-dividend", tags=["Finance - Algorithmic Dividend Pool"])
service = AlgorithmicDividendPoolService()


class DisburseRequest(BaseModel):
    distribution_round: Optional[str] = Field("Q4-2026-REGULAR-DIVIDEND", description="Distribution round code")
    disburse_amount_usd: Optional[float] = Field(250000.0, description="Amount to disburse from pool")


@router.get("/pool", response_model=Dict[str, Any])
def get_dividend_pool() -> Dict[str, Any]:
    try:
        return service.get_pool()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/beneficiaries", response_model=List[Dict[str, Any]])
def get_dividend_beneficiaries() -> List[Dict[str, Any]]:
    try:
        return service.get_beneficiaries()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/disburse", response_model=Dict[str, Any])
def disburse_dividend(req: DisburseRequest) -> Dict[str, Any]:
    try:
        receipt = service.disburse_dividend(
            distribution_round=req.distribution_round if req.distribution_round else "Q4-2026-REGULAR-DIVIDEND",
            disburse_amount_usd=req.disburse_amount_usd if req.disburse_amount_usd is not None else 250000.0,
        )
        return receipt
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
