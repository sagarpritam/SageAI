"""
FastAPI Router for Dynamic Multi-Cloud Geo-Distributed Kubernetes Anycast Ingress & Autonomous Fleet Balancer
"""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from typing import Any, Dict, List, Optional
from app.services.infrastructure.k8s_fleet_balancer import k8s_fleet_service

router = APIRouter(prefix="/api/infrastructure/k8s-fleet", tags=["k8s-fleet"])


class RebalanceFleetRequest(BaseModel):
    strategy: Optional[str] = Field("DYNAMIC_LATENCY_COST_BALANCED", description="Optimization strategy")


@router.get("/telemetry")
async def get_fleet_telemetry() -> Dict[str, Any]:
    """Retrieve global Kubernetes multi-cloud fleet ingress telemetry."""
    return k8s_fleet_service.get_telemetry()


@router.get("/clusters")
async def get_fleet_clusters() -> List[Dict[str, Any]]:
    """Retrieve cluster statuses across AWS EKS, GCP GKE, and Azure AKS."""
    return k8s_fleet_service.get_clusters()


@router.post("/rebalance")
async def rebalance_fleet(req: Optional[RebalanceFleetRequest] = None) -> Dict[str, Any]:
    """Trigger real-time Anycast ingress traffic rebalance across the multi-cloud fleet."""
    try:
        strat = req.strategy if req and req.strategy else "DYNAMIC_LATENCY_COST_BALANCED"
        return k8s_fleet_service.rebalance_fleet(strategy=strat)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
