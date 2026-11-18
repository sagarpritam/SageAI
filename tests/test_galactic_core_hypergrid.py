import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.services.infrastructure.galactic_core_hypergrid import GalacticCoreHypergridService

client = TestClient(app)


def test_galactic_core_hypergrid_service():
    service = GalacticCoreHypergridService()
    telemetry = service.get_telemetry()
    assert telemetry["grid_id"] == "GCH-SGR-A-01"
    assert telemetry["penrose_extraction_efficiency_pct"] >= 90.0
    assert telemetry["total_power_harvested_exawatts"] >= 80000.0

    nodes = service.get_subgrid_nodes()
    assert len(nodes) >= 4

    receipt = service.modulate_power(
        node_id="SGR-RING-01",
        target_arm="Orion Spur Deep Trunk",
        modulated_power_exawatts=5000.0,
    )
    assert receipt["dispatch_id"].startswith("DSP-SGR-")
    assert receipt["status"] == "DISPATCHED_INTO_HYPERGRID"
    assert receipt["modulated_power_exawatts"] == 5000.0


def test_galactic_core_hypergrid_api_endpoints():
    res_tel = client.get("/api/infrastructure/galactic-hypergrid/telemetry")
    assert res_tel.status_code == 200
    assert res_tel.json()["grid_id"] == "GCH-SGR-A-01"

    res_nodes = client.get("/api/infrastructure/galactic-hypergrid/nodes")
    assert res_nodes.status_code == 200
    assert len(res_nodes.json()) >= 4

    res_mod = client.post(
        "/api/infrastructure/galactic-hypergrid/modulate-power",
        json={
            "node_id": "SGR-RING-01",
            "target_arm": "Orion Spur Deep Trunk",
            "modulated_power_exawatts": 3500.0,
        },
    )
    assert res_mod.status_code == 200
    data = res_mod.json()
    assert data["dispatch_id"].startswith("DSP-SGR-")
    assert data["status"] == "DISPATCHED_INTO_HYPERGRID"
