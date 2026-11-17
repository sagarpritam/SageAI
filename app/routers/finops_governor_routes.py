from typing import Any, Dict, List, Optional
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.services.finance.finops_cost_governor import FinopsCostGovernorService

router = APIRouter(prefix="/api/finance/finops", tags=["Finance - FinOps Cost Governor"])
service = FinopsCostGovernorService()


class OptimizeRequest(BaseModel):
    workload_id: str = Field(..., description="Target workload identifier to optimize")
    action: str = Field("RIGHTSIZE_AND_THROTTLE", description="FinOps optimization policy action")
    throttle_budget_pct: Optional[float] = Field(15.0, description="Percentage throttle / rightsizing target")


@router.get("/telemetry", response_model=Dict[str, Any])
def get_finops_telemetry() -> Dict[str, Any]:
    try:
        return service.get_telemetry()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/workloads", response_model=List[Dict[str, Any]])
def get_finops_workloads() -> List[Dict[str, Any]]:
    try:
        return service.get_workloads()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/optimize", response_model=Dict[str, Any])
def optimize_finops_workload(req: OptimizeRequest) -> Dict[str, Any]:
    try:
        receipt = service.optimize_workload(
            workload_id=req.workload_id,
            action=req.action,
            throttle_budget_pct=req.throttle_budget_pct if req.throttle_budget_pct is not None else 15.0,
        )
        return receipt
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
