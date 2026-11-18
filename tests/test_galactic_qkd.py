import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.services.security.galactic_qkd_repeater import GalacticQKDRepeaterService

client = TestClient(app)


def test_galactic_qkd_service():
    service = GalacticQKDRepeaterService()
    posture = service.get_posture()
    assert posture["constellation_system_id"] == "galactic-qkd-orion-01"
    assert posture["bell_state_fidelity_pct"] >= 99.99
    assert posture["arm_coverage_range_lightyears"] >= 5000.0

    constellations = service.list_constellations()
    assert len(constellations) >= 4

    receipt = service.distribute_keys(constellation_id="const-sol-centauri-arc", keys_batch_size=1000000)
    assert receipt["success"] is True
    assert receipt["status"] == "GALACTIC_KEYS_DISTRIBUTED"
    assert receipt["keys_distributed"] == 1000000


def test_galactic_qkd_api_endpoints():
    res_pos = client.get("/api/security/galactic-qkd/posture")
    assert res_pos.status_code == 200
    assert res_pos.json()["constellation_system_id"] == "galactic-qkd-orion-01"

    res_cst = client.get("/api/security/galactic-qkd/constellations")
    assert res_cst.status_code == 200
    assert len(res_cst.json()) >= 4

    res_dst = client.post(
        "/api/security/galactic-qkd/distribute-keys",
        json={"constellation_id": "const-sol-centauri-arc", "keys_batch_size": 1000000},
    )
    assert res_dst.status_code == 200
    data_dst = res_dst.json()
    assert data_dst["success"] is True
    assert data_dst["status"] == "GALACTIC_KEYS_DISTRIBUTED"
