import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.services.security.wormhole_transit_perimeter import WormholeTransitPerimeterService

client = TestClient(app)


def test_wormhole_transit_service():
    service = WormholeTransitPerimeterService()
    posture = service.get_posture()
    assert posture["perimeter_id"] == "wormhole-perimeter-gate-01"
    assert posture["throat_diameter_meters"] >= 400.0
    assert posture["cauchy_horizon_stability_pct"] >= 99.9

    gates = service.list_gates()
    assert len(gates) >= 4

    receipt = service.stabilize_throat(
        gate_id="gate-sol-centauri-nexus-01",
        exotic_mass_kg=1.5e15,
    )
    assert receipt["success"] is True
    assert receipt["status"] == "WORMHOLE_THROAT_STABILIZED"
    assert receipt["cauchy_stability_pct"] >= 99.99


def test_wormhole_transit_api_endpoints():
    res_pos = client.get("/api/security/wormhole-transit/posture")
    assert res_pos.status_code == 200
    assert res_pos.json()["perimeter_id"] == "wormhole-perimeter-gate-01"

    res_gat = client.get("/api/security/wormhole-transit/gates")
    assert res_gat.status_code == 200
    assert len(res_gat.json()) >= 4

    res_stb = client.post(
        "/api/security/wormhole-transit/stabilize-throat",
        json={"gate_id": "gate-sol-centauri-nexus-01", "exotic_mass_kg": 1.5e15},
    )
    assert res_stb.status_code == 200
    data_stb = res_stb.json()
    assert data_stb["success"] is True
    assert data_stb["status"] == "WORMHOLE_THROAT_STABILIZED"
