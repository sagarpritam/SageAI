from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional
from app.services.infrastructure.subsea_co2_mineralization_loop import SubseaCo2MineralizationService

router = APIRouter(prefix="/api/infrastructure/subsea-co2-mineralization", tags=["Subsea CO2 Mineralization"])
service = SubseaCo2MineralizationService()


class InjectCo2Request(BaseModel):
    well_id: Optional[str] = "wellhead-reykjanes-ridge-01"
    injected_tons: Optional[float] = 5000.0


@router.get("/telemetry")
def get_telemetry():
    return service.get_telemetry()


@router.get("/injection-wells")
def get_injection_wells():
    return service.list_injection_wells()


@router.post("/inject-co2")
def inject_co2(req: InjectCo2Request):
    return service.inject_co2(
        well_id=req.well_id or "wellhead-reykjanes-ridge-01",
        injected_tons=req.injected_tons if req.injected_tons is not None else 5000.0,
    )
