"""FastAPI Router for Sub-Millisecond Global DB Cross-Region Shard Quorum & Chaos Evacuation Engine."""

from typing import Any, Dict, List, Optional
from fastapi import APIRouter
from pydantic import BaseModel, Field

from app.services.infrastructure.global_db_shard_quorum import global_db_shard_service

router = APIRouter(prefix="/api/infrastructure/db-quorum", tags=["Global DB Shard Quorum"])


class EvacuateRegionRequest(BaseModel):
    region: Optional[str] = Field("us-east-1", description="Cloud region experiencing degradation or brownout")
    reason: Optional[str] = Field("AWS_AZ_BROWNOUT_DETECTED", description="Chaos injection or outage trigger")


@router.get("/nodes", response_model=List[Dict[str, Any]])
async def get_nodes():
    """Returns all multi-cloud distributed database shard nodes and Raft consensus states."""
    return global_db_shard_service.get_nodes()


@router.get("/metrics", response_model=Dict[str, Any])
async def get_metrics():
    """Returns cross-cloud Raft consensus term, RPO/RTO metrics, and immutable WAL replication status."""
    return global_db_shard_service.get_metrics()


@router.post("/evacuate")
async def evacuate_region(req: EvacuateRegionRequest):
    """Triggers sub-12ms Raft consensus leader election and immutable WAL flush to WORM storage."""
    receipt = global_db_shard_service.evacuate_region(
        target_region=req.region or "us-east-1",
        reason=req.reason or "AWS_AZ_BROWNOUT_DETECTED",
    )
    return {"status": "SUCCESS", "receipt": receipt}
