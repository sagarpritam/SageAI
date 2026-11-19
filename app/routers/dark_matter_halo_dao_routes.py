from typing import Any, Dict, List
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.services.finance.dark_matter_halo_dao import DarkMatterHaloDAOService

router = APIRouter(
    prefix="/api/finance/dark-matter-halo-dao",
    tags=["Dark Matter Halo DAO (CFO)"],
)

service = DarkMatterHaloDAOService()


class AuctionNotesRequest(BaseModel):
    tranche_id: str = Field(..., description="Target halo tranche ID")
    capital_quadrillion_usd: float = Field(
        ..., gt=0, description="Capital allocation to deploy in quadrillion USD"
    )


@router.get("/summary", response_model=Dict[str, Any])
async def get_dao_summary() -> Dict[str, Any]:
    try:
        return service.get_dao_summary()
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))


@router.get("/tranches", response_model=List[Dict[str, Any]])
async def get_halo_tranches() -> List[Dict[str, Any]]:
    try:
        return service.get_halo_tranches()
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))


@router.post("/auction", response_model=Dict[str, Any])
async def auction_halo_notes(req: AuctionNotesRequest) -> Dict[str, Any]:
    try:
        return service.auction_halo_notes(
            tranche_id=req.tranche_id,
            capital_quadrillion_usd=req.capital_quadrillion_usd,
        )
    except ValueError as val_err:
        raise HTTPException(status_code=400, detail=str(val_err))
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))
