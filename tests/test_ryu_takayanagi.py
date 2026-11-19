from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_ryu_takayanagi_telemetry_and_channels():
    res = client.get("/api/infrastructure/ryu-takayanagi/telemetry")
    assert res.status_code == 200
    data = res.json()
    assert data["backbone_id"] == "RT-ENTANGLEMENT-WEDGE-01"
    assert data["optical_bus_throughput_pbps"] >= 3600.0
    assert data["boundary_dimension"] == 4

    res_ch = client.get("/api/infrastructure/ryu-takayanagi/channels")
    assert res_ch.status_code == 200
    channels = res_ch.json()
    assert len(channels) >= 4

def test_ryu_takayanagi_reconstruct_bulk():
    res = client.post("/api/infrastructure/ryu-takayanagi/reconstruct-bulk", json={
        "channel_id": "RT-MINIMAL-SURFACE-ALPHA",
        "subregion_size_l": 12.5
    })
    assert res.status_code == 200
    data = res.json()
    assert "RT-RECON-" in data["reconstruction_id"]
    assert data["status"] == "BULK_OPERATOR_RECONSTRUCTED_VERIFIED"
