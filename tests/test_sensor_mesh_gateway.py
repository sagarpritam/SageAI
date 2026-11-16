"""
Pytest suite for SageAI Real-Time Distributed Sensor Mesh Telemetry & Ingestion Gateway.
Tests 112 sensor nodes, cluster latency metrics, real-time event ingestion, and FastAPI routes.
"""

import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.services.telemetry.sensor_mesh_gateway import (
    sensor_mesh_gateway,
    SensorMeshGateway,
)


@pytest.fixture
def client():
    return TestClient(app)


def test_sensor_mesh_gateway_service():
    """Verify sensor mesh nodes and telemetry ingestion."""
    service = SensorMeshGateway()
    nodes = service.list_nodes()
    assert len(nodes) == 112

    # Cluster node breakdown
    apex_nodes = service.list_nodes("apex-cluster")
    assert len(apex_nodes) == 24
    hyper_nodes = service.list_nodes("hyperscale-cluster")
    assert len(hyper_nodes) == 64

    # Summary
    summary = service.get_mesh_summary()
    assert summary["total_sensor_nodes"] == 112
    assert summary["overall_mean_latency_ms"] < 0.20
    assert summary["sla_boundary_passed"] is True
    assert summary["aggregate_xdp_packet_drop_pps"] > 50000

    # Ingestion
    ingest_res = service.ingest_event(
        cluster_id="apex-cluster",
        node_id="apex-cluster-node-01",
        event_type="IMDS_SSRF_CLAMPED",
        source_ip="10.10.10.10",
        destination_ip="169.254.169.254",
        hook_action="XDP_DROP",
    )
    assert ingest_res["event_id"].startswith("EVT-")
    assert ingest_res["merkle_record_hash"] is not None
    assert len(service.get_recent_events()) >= 5


def test_sensor_mesh_fastapi_endpoints(client):
    """Test FastAPI sensor mesh routes."""
    # GET /api/telemetry/sensor-mesh/nodes
    res = client.get("/api/telemetry/sensor-mesh/nodes")
    assert res.status_code == 200
    data = res.json()
    assert data["total_nodes_returned"] == 112
    assert data["summary"]["sla_boundary_passed"] is True
    assert len(data["recent_events"]) > 0

    # POST /api/telemetry/sensor-mesh/ingest
    payload = {
        "cluster_id": "hyperscale-cluster",
        "node_id": "hyperscale-cluster-node-05",
        "event_type": "REVERSE_SHELL_PORT_SEVERED",
        "source_ip": "172.16.0.4",
        "destination_ip": "198.51.100.1",
        "hook_action": "XDP_DROP",
    }
    ingest_res = client.post("/api/telemetry/sensor-mesh/ingest", json=payload)
    assert ingest_res.status_code == 200
    ingest_data = ingest_res.json()
    assert ingest_data["status"] == "EVENT_INGESTED"
    assert ingest_data["event"]["event_type"] == "REVERSE_SHELL_PORT_SEVERED"
