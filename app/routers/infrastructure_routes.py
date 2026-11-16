"""
FastAPI Router for Multi-Cloud Infrastructure & Automated Staging Cluster Orchestration.
"""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from typing import Optional

from app.services.infrastructure.cluster_orchestrator import (
    get_cluster_orchestrator,
)

router = APIRouter(
    prefix="/api/infrastructure",
    tags=["Multi-Cloud Infrastructure & Cluster Orchestration"],
)


class SpinUpStagingRequest(BaseModel):
    target_cloud: str = Field(
        default="DUAL_CLOUD_HA",
        description="Target cloud platform: GCP, AWS, or DUAL_CLOUD_HA",
    )
    environment: str = Field(
        default="staging",
        description="Deployment tier: staging or production",
    )
    enable_pqc: bool = Field(
        default=True,
        description="Enforce quantum-resistant PQC mutual TLS in Istio mesh",
    )
    node_count: int = Field(
        default=2,
        ge=1,
        le=10,
        description="Number of worker nodes per cluster",
    )


class TeardownRequest(BaseModel):
    cluster_id: str = Field(
        ...,
        description="ID of the cluster to drain and scale down",
    )


@router.get("/clusters")
async def list_clusters():
    """List all registered multi-cloud sovereign clusters."""
    orchestrator = get_cluster_orchestrator()
    return {"clusters": orchestrator.get_clusters()}


@router.get("/clusters/{cluster_id}")
async def get_cluster_detail(cluster_id: str):
    """Retrieve telemetry for a specific cluster."""
    orchestrator = get_cluster_orchestrator()
    cluster = orchestrator.get_cluster(cluster_id)
    if not cluster:
        raise HTTPException(status_code=404, detail=f"Cluster '{cluster_id}' not found.")
    return cluster


@router.post("/spin-up")
async def spin_up_staging_route(request: SpinUpStagingRequest):
    """Execute automated staging cluster spin-up via Terraform and Helm."""
    orchestrator = get_cluster_orchestrator()
    return orchestrator.spin_up_staging(
        target_cloud=request.target_cloud,
        environment=request.environment,
        enable_pqc=request.enable_pqc,
        node_count=request.node_count,
    )


@router.post("/teardown")
async def teardown_staging_route(request: TeardownRequest):
    """Drain staging pods and place cluster in standby."""
    orchestrator = get_cluster_orchestrator()
    try:
        return orchestrator.teardown_staging(request.cluster_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.get("/metrics")
async def get_infrastructure_metrics():
    """Return aggregated multi-cloud infrastructure and PQC mesh telemetry."""
    orchestrator = get_cluster_orchestrator()
    return orchestrator.get_metrics()
