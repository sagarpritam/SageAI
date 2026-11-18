from fastapi import APIRouter
from pydantic import BaseModel, Field
from typing import Dict, Any, List, Optional
from app.services.finance.intergalactic_reserve_clearinghouse import IntergalacticReserveService

router = APIRouter(prefix="/api/finance/intergalactic-reserve", tags=["Intergalactic Reserve Clearinghouse"])
service = IntergalacticReserveService()


class ClearSettlementRequest(BaseModel):
    pool_id: Optional[str] = Field("pool-sol-alpha-centauri-01", description="Liquidity pool ID")
    settlement_usd: Optional[float] = Field(5000000000.0, description="Settlement amount in USD")


@router.get("/summary")
def get_summary() -> Dict[str, Any]:
    return service.get_summary()


@router.get("/pools")
def list_pools() -> List[Dict[str, Any]]:
    return service.list_pools()


@router.post("/clear-settlement")
def clear_settlement(payload: ClearSettlementRequest) -> Dict[str, Any]:
    return service.clear_intergalactic_settlement(
        pool_id=payload.pool_id or "pool-sol-alpha-centauri-01",
        settlement_usd=payload.settlement_usd if payload.settlement_usd is not None else 5000000000.0,
    )
