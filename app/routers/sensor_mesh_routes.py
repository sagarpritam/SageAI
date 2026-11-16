"""
FastAPI Router for SageAI Real-Time Distributed Sensor Mesh Telemetry & Ingestion Gateway.
Serves node health statuses across all 112 sensor nodes and ingests real-time telemetry events.
"""

from typing import Any, Dict, Optional
from fastapi import APIRouter, HTTPException, Query
from pydantic import BaseModel, Field

from app.services.telemetry.sensor_mesh_gateway import sensor_mesh_gateway

router = APIRouter(
    prefix="/api/telemetry/sensor-mesh",
    tags=["Distributed Sensor Mesh Telemetry Gateway"],
)


class IngestTelemetryRequest(BaseModel):
    cluster_id: str = Field(..., description="Target cluster identifier")
    node_id: str = Field(..., description="Sensor node identifier")
    event_type: str = Field(..., description="Telemetry event type (e.g. IMDS_SSRF_CLAMPED)")
    source_ip: str = Field(default="10.0.0.1", description="Source IP address")
    destination_ip: str = Field(default="10.0.0.2", description="Destination IP address")
    hook_action: str = Field(default="XDP_DROP", description="Kernel action taken")


@router.get("/nodes")
async def list_sensor_nodes(cluster_id: Optional[str] = Query(None)) -> Dict[str, Any]:
    """List all 112 active sensor nodes and aggregate health metrics."""
    try:
        nodes = sensor_mesh_gateway.list_nodes(cluster_id)
        summary = sensor_mesh_gateway.get_mesh_summary()
        recent_events = sensor_mesh_gateway.get_recent_events(limit=10)
        return {
            "total_nodes_returned": len(nodes),
            "summary": summary,
            "nodes": nodes,
            "recent_events": recent_events,
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to list sensor nodes: {str(e)}")


@router.post("/ingest")
async def ingest_sensor_telemetry(req: IngestTelemetryRequest) -> Dict[str, Any]:
    """Ingest real-time packet drop or anomaly event from a deployed sensor node."""
    try:
        event = sensor_mesh_gateway.ingest_event(
            cluster_id=req.cluster_id,
            node_id=req.node_id,
            event_type=req.event_type,
            source_ip=req.source_ip,
            destination_ip=req.destination_ip,
            hook_action=req.hook_action,
        )
        return {
            "status": "EVENT_INGESTED",
            "event": event,
            "message": f"Telemetry event {event['event_id']} ingested and sealed with Merkle audit hash.",
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to ingest event: {str(e)}")
