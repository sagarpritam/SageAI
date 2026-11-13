"""
FastAPI Router for Capability 159: Perverse Sheaf, Intersection Cohomology & Deligne-Lusztig Character Shield.
"""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.services.perverse_sheaf_deligne.perverse_sheaf_deligne import (
    get_perverse_sheaf_deligne_shield,
)

router = APIRouter(
    prefix="/api/perverse-sheaf-deligne",
    tags=["Capability 159: Perverse Sheaf & Deligne-Lusztig Shield"],
)


class SealPerverseSheafRequest(BaseModel):
    stratum_id: str = Field(
        ..., description="ID of the perverse sheaf stratification configuration"
    )
    variety_dimension: int = Field(
        default=6, ge=2, le=32, description="Underlying algebraic variety dimension"
    )
    strata_depth: int = Field(
        default=8, ge=2, le=32, description="Stratification Whitney condition depth"
    )
    frobenius_weight: int = Field(
        default=4, ge=1, le=16, description="Deligne Frobenius eigenvalue weight"
    )
    perverse_gain: float = Field(
        default=1.6,
        ge=0.85,
        le=2.5,
        description="BBDG intersection cohomology gain multiplier",
    )


@router.get("/strata")
async def list_perverse_strata():
    """List registered perverse sheaf stratification configurations."""
    sh = get_perverse_sheaf_deligne_shield()
    return {"strata": sh.get_strata()}


@router.post("/seal-perverse")
async def seal_perverse_route(request: SealPerverseSheafRequest):
    """Verify BBDG decomposition theorem and lock Deligne-Lusztig character sheaves."""
    sh = get_perverse_sheaf_deligne_shield()
    try:
        return sh.seal_perverse_sheaf(
            stratum_id=request.stratum_id,
            variety_dimension=request.variety_dimension,
            strata_depth=request.strata_depth,
            frobenius_weight=request.frobenius_weight,
            perverse_gain=request.perverse_gain,
        )
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.get("/metrics")
async def get_perverse_metrics_route():
    """Return aggregate Perverse Sheaf & Deligne-Lusztig Shield telemetry."""
    sh = get_perverse_sheaf_deligne_shield()
    return sh.get_perverse_metrics()

