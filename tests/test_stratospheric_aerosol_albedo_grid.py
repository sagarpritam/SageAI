from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_stratospheric_aerosol_albedo_telemetry():
    response = client.get("/api/infrastructure/stratospheric-aerosol-albedo/telemetry")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "CALCITE_AEROSOL_DISPERSAL_NOMINAL"
    assert data["injection_altitude_km"] >= 20.0
    assert data["radiative_forcing_offset_w_per_m2"] <= -1.0
    assert data["ozone_depletion_potential"] == 0.0
    assert data["active_drone_fleets"] >= 4


def test_stratospheric_aerosol_albedo_fleets():
    response = client.get("/api/infrastructure/stratospheric-aerosol-albedo/fleets")
    assert response.status_code == 200
    fleets = response.json()
    assert isinstance(fleets, list)
    assert len(fleets) >= 4
    first = fleets[0]
    assert "fleet_id" in first
    assert "calcite_payload_tons" in first
    assert "optical_depth_tau" in first


def test_stratospheric_aerosol_albedo_disperse():
    response = client.post(
        "/api/infrastructure/stratospheric-aerosol-albedo/disperse-aerosol",
        json={"fleet_id": "aerosol-fleet-equatorial-01", "tons": 120.0},
    )
    assert response.status_code == 200
    receipt = response.json()
    assert receipt["success"] is True
    assert receipt["status"] == "ALBEDO_MODIFICATION_DISPERSED"
    assert "ALBEDO-DISP-" in receipt["receipt_id"]
    assert receipt["dispersed_calcite_tons"] == 120.0
