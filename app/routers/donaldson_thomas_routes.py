from fastapi import APIRouter
from pydantic import BaseModel, Field
from typing import Optional
from app.services.finance.donaldson_thomas_dao import donaldson_thomas_service

router = APIRouter(
    prefix="/api/finance/donaldson-thomas-dao",
    tags=["Donaldson-Thomas Invariant & Cohomological Hall Algebra Arbitrage DAO"],
)


class StakeDtRequest(BaseModel):
    vault_id: str = Field(..., description="Target Donaldson-Thomas vault identifier")
    stake_volume_quadrillion_usd: Optional[float] = Field(
        50.0, description="Capital allocation volume in Quadrillion USD"
    )


@router.get("/summary")
async def get_dt_summary():
    return donaldson_thomas_service.get_summary()


@router.get("/vaults")
async def list_dt_vaults():
    return donaldson_thomas_service.list_vaults()


@router.post("/stake")
async def stake_dt_capital(request: StakeDtRequest):
    return donaldson_thomas_service.stake_dt_capital(
        vault_id=request.vault_id,
        stake_volume_quadrillion_usd=request.stake_volume_quadrillion_usd if request.stake_volume_quadrillion_usd is not None else 50.0,
    )
