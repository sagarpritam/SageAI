from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_geothermal_supercritical_telemetry():
    response = client.get("/api/infrastructure/geothermal-supercritical/telemetry")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "SUPERCRITICAL_THERMAL_TAP_ACTIVE"
    assert data["net_electrical_output_mw"] >= 500.0
    assert data["subsurface_rock_temperature_celsius"] >= 450.0
    assert data["datacenter_pue"] <= 1.015


def test_geothermal_supercritical_wells():
    response = client.get("/api/infrastructure/geothermal-supercritical/wells")
    assert response.status_code == 200
    wells = response.json()
    assert isinstance(wells, list)
    assert len(wells) >= 4
    first = wells[0]
    assert "well_id" in first
    assert "output_mw" in first


def test_geothermal_supercritical_modulate_turbine():
    response = client.post(
        "/api/infrastructure/geothermal-supercritical/modulate-turbine",
        json={"well_id": "well-reykjanes-deep-01", "flow_rate_kg_s": 65.0},
    )
    assert response.status_code == 200
    receipt = response.json()
    assert receipt["success"] is True
    assert receipt["status"] == "SUPERCRITICAL_TURBINE_OPTIMIZED"
    assert receipt["flow_rate_kg_s"] == 65.0
    assert "GEO-MOD-" in receipt["receipt_id"]
