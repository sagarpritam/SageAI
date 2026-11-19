from typing import Optional
from fastapi import APIRouter
from pydantic import BaseModel

from app.services.finance.universal_expansion_clearinghouse import UniversalExpansionClearinghouseService

router = APIRouter(prefix="/api/finance/universal-expansion-clearinghouse", tags=["universal-expansion-clearinghouse"])
service = UniversalExpansionClearinghouseService()


class AuctionDerivativesRequest(BaseModel):
    tranche_id: str
    capital_quadrillion_usd: Optional[float] = 10.0


@router.get("/summary")
def get_summary():
    return service.get_summary()


@router.get("/tranches")
def list_tranches():
    return service.list_tranches()


@router.post("/auction")
def auction_derivatives(req: AuctionDerivativesRequest):
    return service.auction_derivatives(
        tranche_id=req.tranche_id,
        capital_quadrillion_usd=req.capital_quadrillion_usd or 10.0,
    )
