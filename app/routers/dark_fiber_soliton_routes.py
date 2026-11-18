from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional
from app.services.security.dark_fiber_soliton_mesh import DarkFiberSolitonService

router = APIRouter(prefix="/api/security/dark-fiber-soliton", tags=["Dark Fiber Soliton"])
service = DarkFiberSolitonService()


class RecalibrateSolitonRequest(BaseModel):
    cable_id: Optional[str] = "cable-transpac-unity-01"
    pulse_bias_mw: Optional[float] = 12.4


@router.get("/posture")
def get_posture():
    return service.get_posture()


@router.get("/cables")
def get_cables():
    return service.list_cables()


@router.post("/recalibrate")
def recalibrate_soliton(req: RecalibrateSolitonRequest):
    return service.recalibrate_soliton(
        cable_id=req.cable_id or "cable-transpac-unity-01",
        pulse_bias_mw=req.pulse_bias_mw if req.pulse_bias_mw is not None else 12.4,
    )
