from fastapi import APIRouter
from pydantic import BaseModel, Field
from typing import Dict, Any, List, Optional
from app.services.finance.sovereign_lunar_ice_syndicate_clearing import SovereignLunarIceSyndicateService

router = APIRouter(prefix="/api/finance/sovereign-lunar-ice", tags=["Sovereign Lunar Ice Syndicate"])
service = SovereignLunarIceSyndicateService()


class HydrationSettlementRequest(BaseModel):
    reserve_id: Optional[str] = Field("lunar-ice-res-shackleton-01", description="Lunar reserve silo ID")
    settlement_usd: Optional[float] = Field(45000000.0, description="Settlement amount in USD")
    water_ice_tons: Optional[float] = Field(750.0, description="Allocated water ice in metric tons")


@router.get("/summary")
def get_summary() -> Dict[str, Any]:
    return service.get_summary()


@router.get("/reserves")
def list_reserves() -> List[Dict[str, Any]]:
    return service.list_reserves()


@router.post("/settle-hydration-forward")
def settle_hydration_forward(payload: HydrationSettlementRequest) -> Dict[str, Any]:
    return service.settle_hydration_forward(
        reserve_id=payload.reserve_id or "lunar-ice-res-shackleton-01",
        settlement_usd=payload.settlement_usd if payload.settlement_usd is not None else 45000000.0,
        water_ice_tons=payload.water_ice_tons if payload.water_ice_tons is not None else 750.0,
    )
