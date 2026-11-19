from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_modular_kms_telemetry_and_channels():
    res = client.get("/api/infrastructure/modular-kms/telemetry")
    assert res.status_code == 200
    data = res.json()
    assert data["backbone_id"] == "TOMITA-KMS-BACKBONE-01"
    assert data["von_neumann_algebra_type"] == "TYPE_III_1_HYPERFINITE_FACTOR"
    assert data["optical_bus_throughput_pbps"] >= 4000.0

    res_ch = client.get("/api/infrastructure/modular-kms/channels")
    assert res_ch.status_code == 200
    channels = res_ch.json()
    assert len(channels) >= 4

def test_modular_kms_evolve_automorphism():
    res = client.post("/api/infrastructure/modular-kms/evolve-automorphism", json={
        "channel_id": "TOMITA-MODULAR-ALPHA",
        "flow_time_t": 14.5
    })
    assert res.status_code == 200
    data = res.json()
    assert "KMS-EVOLVE-" in data["evolution_id"]
    assert data["status"] == "MODULAR_AUTOMORPHISM_EVOLVED_OPTIMAL"
