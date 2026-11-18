from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_neutrino_flux_tomography_posture():
    response = client.get("/api/security/neutrino-flux-tomography/posture")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "NEUTRINO_MANTLE_INVERSION_ACTIVE"
    assert data["total_target_mass_kilotons"] >= 100.0
    assert data["energy_threshold_mev"] <= 2.5
    assert data["spatial_resolution_km"] <= 25.0
    assert data["active_deep_cavern_observatories"] >= 4


def test_neutrino_flux_tomography_observatories():
    response = client.get("/api/security/neutrino-flux-tomography/observatories")
    assert response.status_code == 200
    observatories = response.json()
    assert isinstance(observatories, list)
    assert len(observatories) >= 4
    first = observatories[0]
    assert "obs_id" in first
    assert "depth_mwe" in first
    assert "scintillator_mass_kt" in first


def test_neutrino_flux_tomography_sweep():
    response = client.post(
        "/api/security/neutrino-flux-tomography/sweep-tomography",
        json={"obs_id": "neutrino-obs-gran-sasso-01", "target_layer": "Core-Mantle Boundary D'' Layer"},
    )
    assert response.status_code == 200
    receipt = response.json()
    assert receipt["success"] is True
    assert receipt["status"] == "MANTLE_DENSITY_INVERSION_COMPLETED"
    assert "NEU-TOMO-" in receipt["receipt_id"]
    assert receipt["anomalies_resolved"] == 3
