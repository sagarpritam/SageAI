"""Wave 103 Frontier Labs API routers."""

from fastapi import APIRouter
from pydantic import BaseModel

from app.services.wave103_frontier_labs import (
    get_floer_homology_service,
    get_gromov_witten_service,
    get_khovanov_homology_service,
    get_planetary_schumann_grid_service,
)


class EvaluateQuantumProductRequest(BaseModel):
    curve_id: str
    genus: int = 0


class EvaluateFloerRequest(BaseModel):
    lagrangian_id: str
    maslov_index: int = 2


class EvaluateKhovanovRequest(BaseModel):
    knot_id: str
    crossings: int = 4


class HarvestSchumannRequest(BaseModel):
    node_id: str
    harmonic_hz: float = 7.83


gromov_witten_router = APIRouter(prefix="/api/gromov-witten", tags=["gromov-witten"])
floer_homology_router = APIRouter(prefix="/api/floer-homology", tags=["floer-homology"])
khovanov_homology_router = APIRouter(
    prefix="/api/khovanov-homology", tags=["khovanov-homology"]
)
planetary_schumann_grid_router = APIRouter(
    prefix="/api/planetary-schumann-grid", tags=["planetary-schumann-grid"]
)


@gromov_witten_router.get("/curves")
def list_gromov_witten_curves():
    return {"curves": get_gromov_witten_service().list_curves()}


@gromov_witten_router.post("/evaluate-quantum-product")
def evaluate_gromov_witten_product(req: EvaluateQuantumProductRequest):
    return get_gromov_witten_service().evaluate_quantum_product(req.curve_id, req.genus)


@gromov_witten_router.get("/metrics")
def get_gromov_witten_metrics():
    return get_gromov_witten_service().get_metrics()


@floer_homology_router.get("/lagrangians")
def list_floer_lagrangians():
    return {"lagrangians": get_floer_homology_service().list_lagrangians()}


@floer_homology_router.post("/evaluate-floer")
def evaluate_floer_homology(req: EvaluateFloerRequest):
    return get_floer_homology_service().evaluate_floer(
        req.lagrangian_id, req.maslov_index
    )


@floer_homology_router.get("/metrics")
def get_floer_metrics():
    return get_floer_homology_service().get_metrics()


@khovanov_homology_router.get("/knots")
def list_khovanov_knots():
    return {"knots": get_khovanov_homology_service().list_knots()}


@khovanov_homology_router.post("/evaluate-khovanov")
def evaluate_khovanov_homology(req: EvaluateKhovanovRequest):
    return get_khovanov_homology_service().evaluate_khovanov(req.knot_id, req.crossings)


@khovanov_homology_router.get("/metrics")
def get_khovanov_metrics():
    return get_khovanov_homology_service().get_metrics()


@planetary_schumann_grid_router.get("/nodes")
def list_schumann_nodes():
    return {"nodes": get_planetary_schumann_grid_service().list_nodes()}


@planetary_schumann_grid_router.post("/harvest-schumann-power")
def harvest_schumann_power(req: HarvestSchumannRequest):
    return get_planetary_schumann_grid_service().harvest_schumann_power(
        req.node_id, req.harmonic_hz
    )


@planetary_schumann_grid_router.get("/metrics")
def get_schumann_metrics():
    return get_planetary_schumann_grid_service().get_metrics()
