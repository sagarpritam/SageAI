from fastapi import APIRouter
from pydantic import BaseModel, Field
from typing import Dict, Any, List, Optional
from app.services.finance.kardashev_futures_exchange import KardashevFuturesExchangeService

router = APIRouter(prefix="/api/finance/kardashev-futures-exchange", tags=["Kardashev Energy Futures Exchange"])
service = KardashevFuturesExchangeService()


class ClearTradeRequest(BaseModel):
    contract_id: Optional[str] = Field("kex-contract-dyson-01", description="Kardashev futures contract ID")
    contracts_count: Optional[int] = Field(1500, description="Number of standard contracts to clear")


@router.get("/summary")
def get_summary() -> Dict[str, Any]:
    return service.get_summary()


@router.get("/contracts")
def list_contracts() -> List[Dict[str, Any]]:
    return service.list_contracts()


@router.post("/clear-trade")
def clear_trade(payload: ClearTradeRequest) -> Dict[str, Any]:
    return service.clear_trade(
        contract_id=payload.contract_id or "kex-contract-dyson-01",
        contracts_count=payload.contracts_count if payload.contracts_count is not None else 1500,
    )
