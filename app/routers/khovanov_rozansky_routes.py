"""
FastAPI Router for Capability 158: Categorified Khovanov-Rozansky gl(N) Link Homology Firewall.
"""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.services.khovanov_rozansky_homology.khovanov_rozansky_homology import (
    get_khovanov_rozansky_firewall,
)

router = APIRouter(
    prefix="/api/khovanov-rozansky-homology",
    tags=["Capability 158: Khovanov-Rozansky Homology Firewall"],
)


class SealKhovanovRozanskyRequest(BaseModel):
    complex_id: str = Field(
        ..., description="ID of the Khovanov-Rozansky link homology complex"
    )
    lie_algebra_n: int = Field(
        default=3, ge=2, le=16, description="Rank N of the gl(N) Lie algebra"
    )
    crossing_number: int = Field(
        default=6, ge=2, le=64, description="Link diagram crossing number"
    )
    filtration_depth: int = Field(
        default=8, ge=2, le=32, description="Soergel bimodule filtration depth"
    )
    kr_gain: float = Field(
        default=1.6,
        ge=0.85,
        le=2.5,
        description="Matrix factorization gain multiplier",
    )


@router.get("/complexes")
async def list_kr_complexes():
    """List registered Khovanov-Rozansky homology complex configurations."""
    fw = get_khovanov_rozansky_firewall()
    return {"complexes": fw.get_complexes()}


@router.post("/seal-rozansky")
async def seal_rozansky_route(request: SealKhovanovRozanskyRequest):
    """Verify matrix factorizations and lock categorified Rouquier complexes."""
    fw = get_khovanov_rozansky_firewall()
    try:
        return fw.seal_khovanov_rozansky(
            complex_id=request.complex_id,
            lie_algebra_n=request.lie_algebra_n,
            crossing_number=request.crossing_number,
            filtration_depth=request.filtration_depth,
            kr_gain=request.kr_gain,
        )
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.get("/metrics")
async def get_kr_metrics_route():
    """Return aggregate Khovanov-Rozansky Homology Firewall telemetry."""
    fw = get_khovanov_rozansky_firewall()
    return fw.get_kr_metrics()
