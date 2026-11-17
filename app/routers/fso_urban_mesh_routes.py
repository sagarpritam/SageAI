from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional
from app.services.infrastructure.fso_urban_mesh import fso_urban_mesh

router = APIRouter(prefix="/api/infrastructure/fso-urban-mesh", tags=["FSO Urban Mesh"])

class CalibrateOpticsRequest(BaseModel):
    link_id: Optional[str] = "fso-link-nyse-nj"

@router.get("/telemetry")
def get_mesh_telemetry():
    return fso_urban_mesh.get_mesh_telemetry()

@router.get("/links")
def get_links():
    return fso_urban_mesh.get_links()

@router.post("/calibrate-optics")
def calibrate_optics(payload: CalibrateOpticsRequest):
    return fso_urban_mesh.calibrate_optics(
        link_id=payload.link_id or "fso-link-nyse-nj"
    )