from fastapi import APIRouter
from pydantic import BaseModel, Field
from typing import Dict, Any, List, Optional
from app.services.finance.sovereign_fusion_fuel_clearing import SovereignFusionFuelClearingService

router = APIRouter(prefix="/api/finance/sovereign-fusion-fuel", tags=["Sovereign Fusion Fuel Clearinghouse"])
service = SovereignFusionFuelClearingService()


class FusionForwardRequest(BaseModel):
    vault_id: Optional[str] = Field("fusion-vault-cadarache-01", description="Fusion fuel vault ID")
    settlement_usd: Optional[float] = Field(65000000.0, description="Settlement amount in USD")
    deuterium_kg: Optional[float] = Field(120.0, description="Allocated Deuterium in kg")
    helium3_kg: Optional[float] = Field(45.0, description="Allocated Helium-3 in kg")


@router.get("/summary")
def get_summary() -> Dict[str, Any]:
    return service.get_summary()


@router.get("/vaults")
def list_vaults() -> List[Dict[str, Any]]:
    return service.list_vaults()


@router.post("/settle-forward")
def settle_forward(payload: FusionForwardRequest) -> Dict[str, Any]:
    return service.settle_forward(
        vault_id=payload.vault_id or "fusion-vault-cadarache-01",
        settlement_usd=payload.settlement_usd if payload.settlement_usd is not None else 65000000.0,
        deuterium_kg=payload.deuterium_kg if payload.deuterium_kg is not None else 120.0,
        helium3_kg=payload.helium3_kg if payload.helium3_kg is not None else 45.0,
    )
