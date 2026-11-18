from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional
from app.services.infrastructure.micro_hydro_pumped_storage_mesh import MicroHydroPumpedStorageService

router = APIRouter(prefix="/api/infrastructure/micro-hydro-pumped-storage", tags=["Micro Hydro Pumped Storage"])
service = MicroHydroPumpedStorageService()


class DispatchPowerRequest(BaseModel):
    facility_id: Optional[str] = "phes-cavern-norway-01"
    dispatch_mw: Optional[float] = 300.0


@router.get("/telemetry")
def get_telemetry():
    return service.get_telemetry()


@router.get("/facilities")
def get_facilities():
    return service.list_facilities()


@router.post("/dispatch-power")
def dispatch_power(req: DispatchPowerRequest):
    return service.dispatch_power(
        facility_id=req.facility_id or "phes-cavern-norway-01",
        dispatch_mw=req.dispatch_mw if req.dispatch_mw is not None else 300.0,
    )
