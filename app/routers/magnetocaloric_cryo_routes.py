from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional
from app.services.infrastructure.magnetocaloric_cryo_loop import MagnetocaloricCryoService

router = APIRouter(prefix="/api/infrastructure/magnetocaloric-cryo", tags=["Magnetocaloric Cryo"])
service = MagnetocaloricCryoService()


class DemagnetizeRequest(BaseModel):
    stage_id: Optional[str] = "cadr-stage-15mk-faa"
    field_ramp_t_per_s: Optional[float] = 0.25


@router.get("/telemetry")
def get_telemetry():
    return service.get_telemetry()


@router.get("/stages")
def get_stages():
    return service.list_stages()


@router.post("/demagnetize")
def demagnetize_cycle(req: DemagnetizeRequest):
    return service.demagnetize_cycle(
        stage_id=req.stage_id or "cadr-stage-15mk-faa",
        field_ramp_t_per_s=req.field_ramp_t_per_s if req.field_ramp_t_per_s is not None else 0.25,
    )
