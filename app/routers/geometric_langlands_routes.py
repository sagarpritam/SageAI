from fastapi import APIRouter
from pydantic import BaseModel, Field
from typing import Optional
from app.services.finance.geometric_langlands_dao import geometric_langlands_service

router = APIRouter(
    prefix="/api/finance/geometric-langlands-dao",
    tags=["Geometric Langlands Automorphic Hecke Eigensheaf DAO"],
)


class StakeLanglandsRequest(BaseModel):
    vault_id: str = Field(..., description="Target Geometric Langlands vault identifier")
    stake_volume_quadrillion_usd: Optional[float] = Field(
        50.0, description="Capital allocation volume in Quadrillion USD"
    )


@router.get("/summary")
async def get_langlands_summary():
    return geometric_langlands_service.get_summary()


@router.get("/vaults")
async def list_langlands_vaults():
    return geometric_langlands_service.list_vaults()


@router.post("/stake")
async def stake_langlands_capital(request: StakeLanglandsRequest):
    return geometric_langlands_service.stake_langlands_capital(
        vault_id=request.vault_id,
        stake_volume_quadrillion_usd=request.stake_volume_quadrillion_usd if request.stake_volume_quadrillion_usd is not None else 50.0,
    )
