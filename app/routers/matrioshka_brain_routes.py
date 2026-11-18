from fastapi import APIRouter
from pydantic import BaseModel, Field
from typing import Dict, Any, List, Optional
from app.services.infrastructure.matrioshka_brain_computation import MatrioshkaBrainService

router = APIRouter(prefix="/api/infrastructure/matrioshka-brain", tags=["Matrioshka Brain Computation"])
service = MatrioshkaBrainService()


class DispatchComputeRequest(BaseModel):
    shell_id: Optional[str] = Field("shell-tier-1-inner", description="Target Dyson shell ID")
    flops_allocated_yotta: Optional[float] = Field(250.0, description="Allocated YottaFLOPS compute budget")


@router.get("/telemetry")
def get_telemetry() -> Dict[str, Any]:
    return service.get_telemetry()


@router.get("/shells")
def list_shells() -> List[Dict[str, Any]]:
    return service.list_shells()


@router.post("/dispatch-compute")
def dispatch_compute(payload: DispatchComputeRequest) -> Dict[str, Any]:
    return service.dispatch_compute(
        shell_id=payload.shell_id or "shell-tier-1-inner",
        flops_allocated_yotta=payload.flops_allocated_yotta if payload.flops_allocated_yotta is not None else 250.0,
    )
