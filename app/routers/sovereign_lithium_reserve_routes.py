from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional
from app.services.finance.sovereign_lithium_reserve_facility import SovereignLithiumReserveService

router = APIRouter(prefix="/api/finance/sovereign-lithium-reserve", tags=["Sovereign Lithium Reserve"])
service = SovereignLithiumReserveService()


class ExecuteReserveSwapRequest(BaseModel):
    facility_id: Optional[str] = "lithium-depot-nevada-01"
    swap_amount_usd: Optional[float] = 150000000.0


@router.get("/summary")
def get_summary():
    return service.get_summary()


@router.get("/facilities")
def get_facilities():
    return service.list_facilities()


@router.post("/execute-swap")
def execute_reserve_swap(req: ExecuteReserveSwapRequest):
    return service.execute_reserve_swap(
        facility_id=req.facility_id or "lithium-depot-nevada-01",
        swap_amount_usd=req.swap_amount_usd if req.swap_amount_usd is not None else 150000000.0,
    )
