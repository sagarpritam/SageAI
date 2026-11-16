"""
FastAPI Router for SageAI Continuous Adversary Link Graph & Maltego Visualizer.
Exposes entity-relationship graph topology, network metrics, and dynamic eBPF edge severing.
"""

from typing import Any, Dict, Optional
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.services.intelligence.adversary_link_graph import adversary_link_graph_service

router = APIRouter(
    prefix="/api/intelligence/link-graph",
    tags=["Continuous Adversary Link Graph & Maltego Visualizer"],
)


class SeverEdgeRequest(BaseModel):
    edge_id: str = Field(..., description="ID of relationship edge to sever (e.g. edge-fin8-c2)")
    reason: Optional[str] = Field("Automated eBPF Zero-Copy XDP Clamp", description="Severing rationale")


class RestoreEdgeRequest(BaseModel):
    edge_id: str = Field(..., description="ID of relationship edge to restore")


@router.get("/topology")
async def get_graph_topology(actor: Optional[str] = None) -> Dict[str, Any]:
    """Retrieve full entity nodes and relationship edges topology with optional actor filtering."""
    try:
        return adversary_link_graph_service.get_topology(actor_filter=actor)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch graph topology: {str(e)}")


@router.get("/metrics")
async def get_graph_metrics() -> Dict[str, Any]:
    """Retrieve graph connectivity, threat clustering coefficient, and eBPF coverage metrics."""
    try:
        return adversary_link_graph_service.get_metrics()
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch graph metrics: {str(e)}")


@router.post("/sever-edge")
async def sever_graph_edge(payload: SeverEdgeRequest) -> Dict[str, Any]:
    """Dynamically sever an adversary relationship edge via an eBPF XDP clamp and seal in Merkle ledger."""
    try:
        return adversary_link_graph_service.sever_edge(
            edge_id=payload.edge_id,
            reason=payload.reason or "Automated eBPF Zero-Copy XDP Clamp",
        )
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to sever graph edge: {str(e)}")


@router.post("/restore-edge")
async def restore_graph_edge(payload: RestoreEdgeRequest) -> Dict[str, Any]:
    """Restore a severed graph edge for drill reset or analysis."""
    try:
        return adversary_link_graph_service.restore_edge(edge_id=payload.edge_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to restore graph edge: {str(e)}")
