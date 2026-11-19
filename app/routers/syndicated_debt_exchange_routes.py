from typing import Any, Dict, List
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.services.finance.syndicated_debt_exchange import SyndicatedDebtExchangeService

router = APIRouter(
    prefix="/api/finance/syndicated-debt-exchange",
    tags=["Syndicated Debt Exchange (CFO)"],
)

service = SyndicatedDebtExchangeService()


class IssueDebtRequest(BaseModel):
    facility_id: str = Field(..., description="Target debt facility ID")
    syndicated_capital_quadrillion_usd: float = Field(
        ..., gt=0, description="Syndicated capital auction amount in quadrillion USD"
    )


@router.get("/summary", response_model=Dict[str, Any])
async def get_exchange_summary() -> Dict[str, Any]:
    try:
        return service.get_exchange_summary()
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))


@router.get("/facilities", response_model=List[Dict[str, Any]])
async def get_debt_facilities() -> List[Dict[str, Any]]:
    try:
        return service.get_debt_facilities()
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))


@router.post("/issue", response_model=Dict[str, Any])
async def issue_syndicated_debt(req: IssueDebtRequest) -> Dict[str, Any]:
    try:
        return service.issue_syndicated_debt(
            facility_id=req.facility_id,
            syndicated_capital_quadrillion_usd=req.syndicated_capital_quadrillion_usd,
        )
    except ValueError as val_err:
        raise HTTPException(status_code=400, detail=str(val_err))
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))
