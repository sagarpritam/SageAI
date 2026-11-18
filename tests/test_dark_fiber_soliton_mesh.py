from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_dark_fiber_soliton_posture():
    response = client.get("/api/security/dark-fiber-soliton/posture")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "OPTICAL_SOLITON_ENCRYPTION_ACTIVE"
    assert data["line_rate_throughput_tbps"] >= 500.0
    assert data["soliton_pulse_width_ps"] <= 2.5
    assert data["active_subsea_cables"] >= 4


def test_dark_fiber_soliton_cables():
    response = client.get("/api/security/dark-fiber-soliton/cables")
    assert response.status_code == 200
    cables = response.json()
    assert isinstance(cables, list)
    assert len(cables) >= 4
    first = cables[0]
    assert "cable_id" in first
    assert "throughput_tbps" in first


def test_dark_fiber_soliton_recalibrate():
    response = client.post(
        "/api/security/dark-fiber-soliton/recalibrate",
        json={"cable_id": "cable-transpac-unity-01", "pulse_bias_mw": 12.4},
    )
    assert response.status_code == 200
    receipt = response.json()
    assert receipt["success"] is True
    assert receipt["status"] == "SOLITON_DISPERSION_COMPENSATED"
    assert receipt["pulse_bias_mw"] == 12.4
    assert "SOLITON-REC-" in receipt["receipt_id"]
