"""
FastAPI Router for Capability 161: Non-Abelian Anyon Braiding & Topological Fibonacci Quantum Shield.
"""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.services.fibonacci_anyon_braiding.fibonacci_anyon_braiding import (
    get_fibonacci_anyon_shield,
)

router = APIRouter(
    prefix="/api/fibonacci-anyon-braiding",
    tags=["Capability 161: Fibonacci Anyon Braiding Shield"],
)


class ExecuteBraidRequest(BaseModel):
    braid_id: str = Field(..., description="ID of the Fibonacci anyon braid system")
    generator_index: int = Field(1, ge=1, le=8, description="Artin braid generator index sigma_i")
    braid_turns: int = Field(6, ge=1, le=64, description="Number of braid turns in word")
    topological_order_k: int = Field(5, ge=3, le=12, description="Chern-Simons topological level k")
    braid_gain: float = Field(1.0, ge=0.1, le=10.0, description="Topological field amplification gain")


@router.get("/braids")
async def list_braids():
    """List registered Fibonacci anyon topological braid systems."""
    svc = get_fibonacci_anyon_shield()
    return {"braids": svc.get_braid_systems()}


@router.post("/execute-braid")
async def execute_braid_route(request: ExecuteBraidRequest):
    """Execute non-Abelian Fibonacci anyon unitary braid transformation."""
    svc = get_fibonacci_anyon_shield()
    try:
        return svc.execute_braid(
            braid_id=request.braid_id,
            generator_index=request.generator_index,
            braid_turns=request.braid_turns,
            topological_order_k=request.topological_order_k,
            braid_gain=request.braid_gain,
        )
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.get("/metrics")
async def get_fibonacci_metrics():
    """Return aggregate telemetry on Fibonacci anyon braiding enclaves."""
    svc = get_fibonacci_anyon_shield()
    return svc.get_metrics()

