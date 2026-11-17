from typing import Any, Dict, List, Optional
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.services.infrastructure.multicloud_wan_mesh import MulticloudWanMeshService

router = APIRouter(prefix="/api/infrastructure/multicloud-wan", tags=["Infrastructure - Multi-Cloud WAN Mesh"])
service = MulticloudWanMeshService()


class OptimizePathsRequest(BaseModel):
    routing_policy: Optional[str] = Field("ZERO_EGRESS_LOWEST_LATENCY", description="BGP EVPN routing policy")
    rebalance_ratio_pct: Optional[float] = Field(25.0, description="Percentage of traffic rebalanced")


@router.get("/telemetry", response_model=Dict[str, Any])
def get_wan_telemetry() -> Dict[str, Any]:
    try:
        return service.get_telemetry()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/routes", response_model=List[Dict[str, Any]])
def get_wan_routes() -> List[Dict[str, Any]]:
    try:
        return service.get_routes()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/optimize-paths", response_model=Dict[str, Any])
def optimize_wan_paths(req: OptimizePathsRequest) -> Dict[str, Any]:
    try:
        receipt = service.optimize_paths(
            routing_policy=req.routing_policy if req.routing_policy else "ZERO_EGRESS_LOWEST_LATENCY",
            rebalance_ratio_pct=req.rebalance_ratio_pct if req.rebalance_ratio_pct is not None else 25.0,
        )
        return receipt
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
