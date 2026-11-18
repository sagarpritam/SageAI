from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional
from app.services.security.neutrino_flux_tomography_mesh import NeutrinoFluxTomographyService

router = APIRouter(prefix="/api/security/neutrino-flux-tomography", tags=["Neutrino Flux Tomography"])
service = NeutrinoFluxTomographyService()


class SweepTomographyRequest(BaseModel):
    obs_id: Optional[str] = "neutrino-obs-gran-sasso-01"
    target_layer: Optional[str] = "Core-Mantle Boundary D'' Layer"


@router.get("/posture")
def get_posture():
    return service.get_posture()


@router.get("/observatories")
def get_observatories():
    return service.list_observatories()


@router.post("/sweep-tomography")
def sweep_tomography(req: SweepTomographyRequest):
    return service.sweep_tomography(
        obs_id=req.obs_id or "neutrino-obs-gran-sasso-01",
        target_layer=req.target_layer or "Core-Mantle Boundary D'' Layer",
    )
