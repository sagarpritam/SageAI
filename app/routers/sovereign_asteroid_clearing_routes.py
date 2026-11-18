from fastapi import APIRouter
from pydantic import BaseModel, Field
from typing import Dict, Any, List, Optional
from app.services.finance.sovereign_asteroid_clearinghouse import SovereignAsteroidClearingService

router = APIRouter(prefix="/api/finance/sovereign-asteroid-clearing", tags=["Sovereign Asteroid Clearinghouse"])
service = SovereignAsteroidClearingService()


class AsteroidVoucherRequest(BaseModel):
    asteroid_id: Optional[str] = Field("nea-1986-da-01", description="Near-Earth asteroid ID")
    settlement_usd: Optional[float] = Field(85000000.0, description="Settlement in USD")
    platinum_tons: Optional[float] = Field(35.0, description="Allocated platinum metric tons")
    nickel_tons: Optional[float] = Field(42000.0, description="Allocated nickel metric tons")


@router.get("/summary")
def get_summary() -> Dict[str, Any]:
    return service.get_summary()


@router.get("/asteroids")
def list_asteroids() -> List[Dict[str, Any]]:
    return service.list_asteroids()


@router.post("/settle-voucher")
def settle_voucher(payload: AsteroidVoucherRequest) -> Dict[str, Any]:
    return service.settle_voucher(
        asteroid_id=payload.asteroid_id or "nea-1986-da-01",
        settlement_usd=payload.settlement_usd if payload.settlement_usd is not None else 85000000.0,
        platinum_tons=payload.platinum_tons if payload.platinum_tons is not None else 35.0,
        nickel_tons=payload.nickel_tons if payload.nickel_tons is not None else 42000.0,
    )
