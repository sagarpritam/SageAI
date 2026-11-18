from typing import Any, Dict, List, Optional
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.services.finance.carbon_negative_fuel_exchange import CarbonNegativeFuelExchangeService

router = APIRouter(prefix="/api/finance/carbon-negative-fuel", tags=["Carbon Negative Fuel"])
service = CarbonNegativeFuelExchangeService()


class SettleFuelContractRequest(BaseModel):
    refinery_id: str = Field(..., description="Target DAC synthetic fuel refinery ID")
    barrels: Optional[float] = Field(
        5000.0, description="Volume of synthetic fuel barrels to settle"
    )


@router.get("/summary")
def get_fuel_exchange_summary() -> Dict[str, Any]:
    try:
        return service.get_summary()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/refineries")
def list_fuel_refineries() -> List[Dict[str, Any]]:
    try:
        return service.list_refineries()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/settle-contract")
def settle_fuel_contract(req: SettleFuelContractRequest) -> Dict[str, Any]:
    try:
        return service.settle_contract(
            refinery_id=req.refinery_id,
            barrels=req.barrels or 5000.0,
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
