from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_gravitational_gradient_radar_posture():
    response = client.get("/api/security/gravitational-gradient-radar/posture")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "GRAVITATIONAL_INTERFEROMETRIC_SURVEILLANCE_ACTIVE"
    assert data["interferometer_arm_length_km"] >= 80000.0
    assert data["strain_sensitivity_h_per_sqrt_hz"] <= 1e-20
    assert data["mass_gradient_resolution_eotvos"] <= 0.01
    assert data["active_interferometer_constellations"] >= 3


def test_gravitational_gradient_radar_apertures():
    response = client.get("/api/security/gravitational-gradient-radar/apertures")
    assert response.status_code == 200
    apertures = response.json()
    assert isinstance(apertures, list)
    assert len(apertures) >= 4
    first = apertures[0]
    assert "aperture_id" in first
    assert "baseline_km" in first
    assert "strain_floor" in first


def test_gravitational_gradient_radar_sweep():
    response = client.post(
        "/api/security/gravitational-gradient-radar/sweep-airspace",
        json={"aperture_id": "grav-sat-lagrange-l1", "sector": "Cislunar High-Mass Transit Vector"},
    )
    assert response.status_code == 200
    receipt = response.json()
    assert receipt["success"] is True
    assert receipt["status"] == "GRAVITATIONAL_ANOMALY_RESOLVED"
    assert "GRAV-SWEEP-" in receipt["receipt_id"]
    assert receipt["mass_signatures_resolved"] == 4
