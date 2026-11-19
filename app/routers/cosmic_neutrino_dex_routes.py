from typing import Optional
from fastapi import APIRouter
from pydantic import BaseModel

from app.services.finance.cosmic_neutrino_dex import CosmicNeutrinoDEXService

router = APIRouter(prefix="/api/finance/cosmic-neutrino-dex", tags=["cosmic-neutrino-dex"])
service = CosmicNeutrinoDEXService()


class SettleArbitrageRequest(BaseModel):
    pool_id: str
    arbitrage_volume_quadrillion_usd: Optional[float] = 8.5


@router.get("/summary")
def get_summary():
    return service.get_summary()


@router.get("/pools")
def list_pools():
    return service.list_pools()


@router.post("/arbitrage")
def settle_arbitrage(req: SettleArbitrageRequest):
    return service.settle_arbitrage(
        pool_id=req.pool_id,
        arbitrage_volume_quadrillion_usd=req.arbitrage_volume_quadrillion_usd or 8.5,
    )
