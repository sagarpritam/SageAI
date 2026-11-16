"""
Pytest suite for SageAI Continuous Adversary Link Graph & Maltego Visualizer.
Tests knowledge graph topology, threat clustering metrics, dynamic eBPF edge severing, and FastAPI routes.
"""

import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.services.intelligence.adversary_link_graph import (
    AdversaryLinkGraphService,
    adversary_link_graph_service,
)


@pytest.fixture
def client():
    return TestClient(app)


def test_adversary_link_graph_service():
    """Verify graph topology, actor filtering, and dynamic edge severing logic."""
    service = AdversaryLinkGraphService()
    topo = service.get_topology()
    assert topo["total_nodes"] == 20
    assert topo["total_edges"] == 16
    assert topo["active_links"] == 16
    assert topo["severed_links"] == 0

    # Filter by threat actor
    fin8_topo = service.get_topology(actor_filter="APT-FIN8")
    assert fin8_topo["total_nodes"] > 0
    node_labels = [n["label"] for n in fin8_topo["nodes"]]
    assert "APT-FIN8" in node_labels
    assert "194.26.29.114" in node_labels

    # Graph metrics
    metrics = service.get_metrics()
    assert metrics["total_entities"] == 20
    assert metrics["ebpf_shield_coverage_pct"] == 100.0
    assert metrics["threat_clustering_coefficient"] > 0.8
    assert metrics["maltego_transform_status"] == "GRAPH_TRANSFORM_STREAMING_ONLINE"

    # Sever an edge
    sever_res = service.sever_edge(
        edge_id="edge-fin8-c2",
        reason="Automated eBPF Zero-Copy XDP Clamp drill",
    )
    assert sever_res["status"] == "SEVERED_EBPF_CLAMPED"
    assert sever_res["merkle_record_hash"] is not None

    # Check updated topology reflects severed link
    updated_topo = service.get_topology()
    assert updated_topo["severed_links"] == 1
    severed_edge = next(e for e in updated_topo["edges"] if e["id"] == "edge-fin8-c2")
    assert severed_edge["status"] == "SEVERED_EBPF_CLAMPED"

    # Restore edge
    rest_res = service.restore_edge("edge-fin8-c2")
    assert rest_res["status"] == "ACTIVE_LINK"

    # Error handling on unknown edge
    with pytest.raises(ValueError):
        service.sever_edge("NON_EXISTENT_EDGE")


def test_adversary_link_graph_fastapi_endpoints(client):
    """Test FastAPI link graph endpoints."""
    # GET /api/intelligence/link-graph/topology
    topo_res = client.get("/api/intelligence/link-graph/topology")
    assert topo_res.status_code == 200
    topo = topo_res.json()
    assert topo["total_nodes"] == 20
    assert topo["total_edges"] == 16

    # GET /api/intelligence/link-graph/topology with filter
    filter_res = client.get("/api/intelligence/link-graph/topology?actor=APT-41")
    assert filter_res.status_code == 200
    filter_topo = filter_res.json()
    assert len(filter_topo["nodes"]) > 0

    # GET /api/intelligence/link-graph/metrics
    met_res = client.get("/api/intelligence/link-graph/metrics")
    assert met_res.status_code == 200
    met_data = met_res.json()
    assert met_data["total_entities"] == 20
    assert met_data["ebpf_shield_coverage_pct"] == 100.0

    # POST /api/intelligence/link-graph/sever-edge
    sever_res = client.post(
        "/api/intelligence/link-graph/sever-edge",
        json={"edge_id": "edge-lazarus-c2", "reason": "Pytest automated edge sever"},
    )
    assert sever_res.status_code == 200
    sever_data = sever_res.json()
    assert sever_data["status"] == "SEVERED_EBPF_CLAMPED"

    # POST /api/intelligence/link-graph/restore-edge
    rest_res = client.post(
        "/api/intelligence/link-graph/restore-edge",
        json={"edge_id": "edge-lazarus-c2"},
    )
    assert rest_res.status_code == 200
    rest_data = rest_res.json()
    assert rest_data["status"] == "ACTIVE_LINK"
