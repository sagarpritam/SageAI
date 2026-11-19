import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_holographic_rg_flow_telemetry():
    response = client.get("/api/infrastructure/holographic-rg-flow/telemetry")
    assert response.status_code == 200
    data = response.json()
    assert data["substrate_id"] == "HRGF-ADS-CFT-RADIAL-01"
    assert data["c_theorem_central_charge_ratio"] >= 1.0
    assert data["radial_flow_stability_pct"] >= 99.0
    assert data["active_radial_slices"] >= 4

def test_holographic_rg_flow_stabilize():
    response = client.post(
        "/api/infrastructure/holographic-rg-flow/stabilize",
        json={"slice_id": "HRGF-SLICE-UV-BOUNDARY", "target_warp_factor": 1050.0}
    )
    assert response.status_code == 200
    data = response.json()
    assert "HRGF-STAB-" in data["stabilization_id"]
    assert data["slice_id"] == "HRGF-SLICE-UV-BOUNDARY"
    assert data["flow_status"] == "DILATON_WARP_LOCKED_CONFORMAL"
