"""Wave 101 Frontier Labs API routers."""

from fastapi import APIRouter
from pydantic import BaseModel

from app.services.wave101_frontier_labs import (
    get_connes_spectral_service,
    get_kontsevich_quant_service,
    get_lurie_topos_service,
    get_planetary_alfven_swarm_service,
)


class EvaluateSpectralRequest(BaseModel):
    triple_id: str
    dirac_gap: float = 1.0


class EvaluateStarProductRequest(BaseModel):
    algebra_id: str
    hbar_order: int = 4


class EvaluateDescentRequest(BaseModel):
    site_id: str
    hypercover_depth: int = 3


class HarvestAlfvenRequest(BaseModel):
    node_id: str
    alfven_mach: float = 1.2


connes_spectral_router = APIRouter(
    prefix="/api/connes-spectral", tags=["connes-spectral"]
)
kontsevich_quant_router = APIRouter(
    prefix="/api/kontsevich-quant", tags=["kontsevich-quant"]
)
lurie_topos_router = APIRouter(prefix="/api/lurie-topos", tags=["lurie-topos"])
planetary_alfven_swarm_router = APIRouter(
    prefix="/api/planetary-alfven-swarm", tags=["planetary-alfven-swarm"]
)


@connes_spectral_router.get("/triples")
def list_connes_triples():
    return {"triples": get_connes_spectral_service().list_triples()}


@connes_spectral_router.post("/evaluate-spectral")
def evaluate_connes_spectral(req: EvaluateSpectralRequest):
    return get_connes_spectral_service().evaluate_spectral(req.triple_id, req.dirac_gap)


@connes_spectral_router.get("/metrics")
def get_connes_metrics():
    return get_connes_spectral_service().get_metrics()


@kontsevich_quant_router.get("/algebras")
def list_kontsevich_algebras():
    return {"algebras": get_kontsevich_quant_service().list_algebras()}


@kontsevich_quant_router.post("/evaluate-star-product")
def evaluate_kontsevich_star_product(req: EvaluateStarProductRequest):
    return get_kontsevich_quant_service().evaluate_star_product(
        req.algebra_id, req.hbar_order
    )


@kontsevich_quant_router.get("/metrics")
def get_kontsevich_metrics():
    return get_kontsevich_quant_service().get_metrics()


@lurie_topos_router.get("/sites")
def list_lurie_sites():
    return {"sites": get_lurie_topos_service().list_sites()}


@lurie_topos_router.post("/evaluate-descent")
def evaluate_lurie_descent(req: EvaluateDescentRequest):
    return get_lurie_topos_service().evaluate_descent(req.site_id, req.hypercover_depth)


@lurie_topos_router.get("/metrics")
def get_lurie_metrics():
    return get_lurie_topos_service().get_metrics()


@planetary_alfven_swarm_router.get("/nodes")
def list_alfven_nodes():
    return {"nodes": get_planetary_alfven_swarm_service().list_nodes()}


@planetary_alfven_swarm_router.post("/harvest-alfven-power")
def harvest_alfven_power(req: HarvestAlfvenRequest):
    return get_planetary_alfven_swarm_service().harvest_alfven_power(
        req.node_id, req.alfven_mach
    )


@planetary_alfven_swarm_router.get("/metrics")
def get_alfven_metrics():
    return get_planetary_alfven_swarm_service().get_metrics()
