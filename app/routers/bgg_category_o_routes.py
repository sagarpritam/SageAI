"""
FastAPI Router for Capability 162: BGG Category O Verma Modules & Kazhdan-Lusztig Invariant Shield.
"""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.services.bgg_category_o_shield.bgg_category_o_shield import (
    get_bgg_category_o_shield,
)

router = APIRouter(
    prefix="/api/bgg-category-o-shield",
    tags=["Capability 162: BGG Category O Shield"],
)


class SealVermaRequest(BaseModel):
    module_id: str = Field(..., description="ID of the BGG Category O module block")
    weyl_length: int = Field(3, ge=1, le=16, description="Length of Weyl group element l(w)")
    polynomial_deg_q: int = Field(2, ge=0, le=8, description="Degree of Kazhdan-Lusztig polynomial in q")
    filtration_steps: int = Field(8, ge=2, le=32, description="Loewy composition series filtration steps")
    kl_amplification: float = Field(1.0, ge=0.1, le=10.0, description="Representation-theoretic amplification")


@router.get("/modules")
async def list_modules():
    """List registered Category O highest weight modules."""
    svc = get_bgg_category_o_shield()
    return {"modules": svc.get_modules()}


@router.post("/seal-verma")
async def seal_verma_route(request: SealVermaRequest):
    """Enforce Kazhdan-Lusztig polynomial invariant grading and BGG reciprocity."""
    svc = get_bgg_category_o_shield()
    try:
        return svc.seal_verma(
            module_id=request.module_id,
            weyl_length=request.weyl_length,
            polynomial_deg_q=request.polynomial_deg_q,
            filtration_steps=request.filtration_steps,
            kl_amplification=request.kl_amplification,
        )
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.get("/metrics")
async def get_bgg_metrics():
    """Return aggregate telemetry on Category O representation-theoretic shields."""
    svc = get_bgg_category_o_shield()
    return svc.get_metrics()
