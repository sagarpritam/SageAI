from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional
from app.services.infrastructure.stratospheric_aerosol_albedo_grid import StratosphericAerosolAlbedoService

router = APIRouter(prefix="/api/infrastructure/stratospheric-aerosol-albedo", tags=["Stratospheric Aerosol Albedo"])
service = StratosphericAerosolAlbedoService()


class DisperseAerosolRequest(BaseModel):
    fleet_id: Optional[str] = "aerosol-fleet-equatorial-01"
    tons: Optional[float] = 120.0


@router.get("/telemetry")
def get_telemetry():
    return service.get_telemetry()


@router.get("/fleets")
def get_fleets():
    return service.list_fleets()


@router.post("/disperse-aerosol")
def disperse_aerosol(req: DisperseAerosolRequest):
    return service.disperse_aerosol(
        fleet_id=req.fleet_id or "aerosol-fleet-equatorial-01",
        tons=req.tons if req.tons is not None else 120.0,
    )
