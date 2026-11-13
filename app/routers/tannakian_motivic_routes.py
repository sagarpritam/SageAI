"""
FastAPI Router for Capability 160: Tannakian Duality, Motivic Galois Group & Period Lattice Shield.
"""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.services.tannakian_motivic_shield.tannakian_motivic_shield import (
    get_tannakian_motivic_shield,
)

router = APIRouter(
    prefix="/api/tannakian-motivic-shield",
    tags=["Capability 160: Tannakian Duality & Motivic Galois Group Shield"],
)


class SealTannakianRequest(BaseModel):
    category_id: str = Field(
        ..., description="ID of the neutral Tannakian category configuration"
    )
    tannakian_rank: int = Field(
        default=4, ge=1, le=32, description="Tannakian category linear representation rank"
    )
    period_dimension: int = Field(
        default=8, ge=2, le=64, description="Kontsevich-Zagier Grothendieck period dimension"
    )
    hodge_weight: int = Field(
        default=2, ge=1, le=16, description="Deligne-Hodge mixed motivic weight"
    )
    tannakian_gain: float = Field(
        default=1.6,
        ge=0.85,
        le=2.5,
        description="Neutral Tannakian tensor fiber functor gain multiplier",
    )


@router.get("/categories")
async def list_tannakian_categories():
    """List registered Tannakian category configurations."""
    sh = get_tannakian_motivic_shield()
    return {"categories": sh.get_categories()}


@router.post("/seal-tannakian")
async def seal_tannakian_route(request: SealTannakianRequest):
    """Verify neutral Tannakian category tensor reconstruction and lock motivic Galois group."""
    sh = get_tannakian_motivic_shield()
    try:
        return sh.seal_tannakian_motive(
            category_id=request.category_id,
            tannakian_rank=request.tannakian_rank,
            period_dimension=request.period_dimension,
            hodge_weight=request.hodge_weight,
            tannakian_gain=request.tannakian_gain,
        )
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.get("/metrics")
async def get_tannakian_metrics_route():
    """Return aggregate Tannakian Duality & Motivic Galois Shield telemetry."""
    sh = get_tannakian_motivic_shield()
    return sh.get_tannakian_metrics()

