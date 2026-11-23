from fastapi import APIRouter
from pydantic import BaseModel, Field
from typing import Optional
from app.services.security.seiberg_witten_sentinel import seiberg_witten_service

router = APIRouter(
    prefix="/api/security/seiberg-witten-sentinel",
    tags=["Seiberg-Witten Monopole Sentinel"],
)


class ClampMonopoleRequest(BaseModel):
    sector_id: str = Field(..., description="Target Seiberg-Witten monopole sector identifier")
    spinc_flux_rad: Optional[float] = Field(
        1.5708, description="Spin-c flux in radians"
    )


@router.get("/posture")
async def get_monopole_posture():
    return seiberg_witten_service.get_posture()


@router.get("/sectors")
async def list_monopole_sectors():
    return seiberg_witten_service.list_sectors()


@router.post("/clamp-monopole")
async def clamp_monopole_sector(request: ClampMonopoleRequest):
    return seiberg_witten_service.clamp_monopole(
        sector_id=request.sector_id,
        spinc_flux_rad=request.spinc_flux_rad if request.spinc_flux_rad is not None else 1.5708,
    )
