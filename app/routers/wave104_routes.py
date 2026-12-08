"""Wave 104 Frontier Labs API routers."""

from fastapi import APIRouter
from pydantic import BaseModel

from app.services.wave104_frontier_labs import (
    get_fukaya_ainf_service,
    get_planetary_geodynamo_service,
    get_resurgent_ecalle_service,
    get_syz_mirror_service,
)


class EvaluateMasseyRequest(BaseModel):
    object_id: str
    arity: int = 3


class EvaluateMirrorRequest(BaseModel):
    fibration_id: str
    fiber_dim: int = 3


class EvaluateStokesRequest(BaseModel):
    series_id: str
    borel_radius: float = 1.0


class HarvestGeodynamoRequest(BaseModel):
    node_id: str
    elsasser_number: float = 1.5


fukaya_ainf_router = APIRouter(prefix="/api/fukaya-ainf", tags=["fukaya-ainf"])
syz_mirror_router = APIRouter(prefix="/api/syz-mirror", tags=["syz-mirror"])
resurgent_ecalle_router = APIRouter(
    prefix="/api/resurgent-ecalle", tags=["resurgent-ecalle"]
)
planetary_geodynamo_router = APIRouter(
    prefix="/api/planetary-geodynamo", tags=["planetary-geodynamo"]
)


@fukaya_ainf_router.get("/objects")
def list_fukaya_objects():
    return {"objects": get_fukaya_ainf_service().list_objects()}


@fukaya_ainf_router.post("/evaluate-massey")
def evaluate_fukaya_massey(req: EvaluateMasseyRequest):
    return get_fukaya_ainf_service().evaluate_massey(req.object_id, req.arity)


@fukaya_ainf_router.get("/metrics")
def get_fukaya_metrics():
    return get_fukaya_ainf_service().get_metrics()


@syz_mirror_router.get("/fibrations")
def list_syz_fibrations():
    return {"fibrations": get_syz_mirror_service().list_fibrations()}


@syz_mirror_router.post("/evaluate-mirror")
def evaluate_syz_mirror(req: EvaluateMirrorRequest):
    return get_syz_mirror_service().evaluate_mirror(req.fibration_id, req.fiber_dim)


@syz_mirror_router.get("/metrics")
def get_syz_metrics():
    return get_syz_mirror_service().get_metrics()


@resurgent_ecalle_router.get("/transseries")
def list_resurgent_transseries():
    return {"transseries": get_resurgent_ecalle_service().list_transseries()}


@resurgent_ecalle_router.post("/evaluate-stokes")
def evaluate_resurgent_stokes(req: EvaluateStokesRequest):
    return get_resurgent_ecalle_service().evaluate_stokes(
        req.series_id, req.borel_radius
    )


@resurgent_ecalle_router.get("/metrics")
def get_resurgent_metrics():
    return get_resurgent_ecalle_service().get_metrics()


@planetary_geodynamo_router.get("/nodes")
def list_geodynamo_nodes():
    return {"nodes": get_planetary_geodynamo_service().list_nodes()}


@planetary_geodynamo_router.post("/harvest-geodynamo-power")
def harvest_geodynamo_power(req: HarvestGeodynamoRequest):
    return get_planetary_geodynamo_service().harvest_geodynamo_power(
        req.node_id, req.elsasser_number
    )


@planetary_geodynamo_router.get("/metrics")
def get_geodynamo_metrics():
    return get_planetary_geodynamo_service().get_metrics()
