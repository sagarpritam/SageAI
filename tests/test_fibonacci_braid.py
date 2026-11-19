from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_fibonacci_braid_telemetry_and_channels():
    res = client.get("/api/infrastructure/fibonacci-braid/telemetry")
    assert res.status_code == 200
    data = res.json()
    assert data["backbone_id"] == "FIBONACCI-BRAID-01"
    assert data["golden_ratio_quantum_dimension"] == 1.6180339887
    assert data["optical_bus_throughput_pbps"] >= 3200.0

    res_ch = client.get("/api/infrastructure/fibonacci-braid/channels")
    assert res_ch.status_code == 200
    channels = res_ch.json()
    assert len(channels) >= 4

def test_fibonacci_braid_synthesize_gate():
    res = client.post("/api/infrastructure/fibonacci-braid/synthesize-gate", json={
        "channel_id": "FIBONACCI-BRAID-ALPHA",
        "target_unitary": "HADAMARD_TOPOLOGICAL",
        "solovay_kitaev_depth": 32
    })
    assert res.status_code == 200
    data = res.json()
    assert "FIB-GATE-" in data["synthesis_id"]
    assert data["status"] == "TOPOLOGICAL_GATE_SYNTHESIZED_VERIFIED"
