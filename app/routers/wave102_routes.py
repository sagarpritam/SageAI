"""Wave 102 Frontier Labs API routers."""

from fastapi import APIRouter
from pydantic import BaseModel

from app.services.wave102_frontier_labs import (
    get_ks_wall_crossing_service,
    get_planetary_van_allen_service,
    get_seiberg_witten_service,
    get_witten_cs_service,
)


class EvaluateInvariantRequest(BaseModel):
    link_id: str
    level_k: int = 4


class EvaluateMonopoleRequest(BaseModel):
    manifold_id: str
    spin_c_class: str = "K_X"


class EvaluateBpsRequest(BaseModel):
    chamber_id: str
    bps_index: int = 12


class HarvestBeltRequest(BaseModel):
    node_id: str
    l_shell: float = 2.4


witten_cs_router = APIRouter(
    prefix="/api/witten-chern-simons", tags=["witten-chern-simons"]
)
seiberg_witten_router = APIRouter(prefix="/api/seiberg-witten", tags=["seiberg-witten"])
ks_wall_crossing_router = APIRouter(
    prefix="/api/ks-wall-crossing", tags=["ks-wall-crossing"]
)
planetary_van_allen_router = APIRouter(
    prefix="/api/planetary-van-allen", tags=["planetary-van-allen"]
)


@witten_cs_router.get("/links")
def list_witten_cs_links():
    return {"links": get_witten_cs_service().list_links()}


@witten_cs_router.post("/evaluate-invariant")
def evaluate_witten_cs_invariant(req: EvaluateInvariantRequest):
    return get_witten_cs_service().evaluate_invariant(req.link_id, req.level_k)


@witten_cs_router.get("/metrics")
def get_witten_cs_metrics():
    return get_witten_cs_service().get_metrics()


@seiberg_witten_router.get("/manifolds")
def list_seiberg_witten_manifolds():
    return {"manifolds": get_seiberg_witten_service().list_manifolds()}


@seiberg_witten_router.post("/evaluate-monopole")
def evaluate_seiberg_witten_monopole(req: EvaluateMonopoleRequest):
    return get_seiberg_witten_service().evaluate_monopole(
        req.manifold_id, req.spin_c_class
    )


@seiberg_witten_router.get("/metrics")
def get_seiberg_witten_metrics():
    return get_seiberg_witten_service().get_metrics()


@ks_wall_crossing_router.get("/chambers")
def list_ks_chambers():
    return {"chambers": get_ks_wall_crossing_service().list_chambers()}


@ks_wall_crossing_router.post("/evaluate-bps")
def evaluate_ks_bps(req: EvaluateBpsRequest):
    return get_ks_wall_crossing_service().evaluate_bps(req.chamber_id, req.bps_index)


@ks_wall_crossing_router.get("/metrics")
def get_ks_metrics():
    return get_ks_wall_crossing_service().get_metrics()


@planetary_van_allen_router.get("/nodes")
def list_van_allen_nodes():
    return {"nodes": get_planetary_van_allen_service().list_nodes()}


@planetary_van_allen_router.post("/harvest-belt-power")
def harvest_van_allen_power(req: HarvestBeltRequest):
    return get_planetary_van_allen_service().harvest_belt_power(
        req.node_id, req.l_shell
    )


@planetary_van_allen_router.get("/metrics")
def get_van_allen_metrics():
    return get_planetary_van_allen_service().get_metrics()
