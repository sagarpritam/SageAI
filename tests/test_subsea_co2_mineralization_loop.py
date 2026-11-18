from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_subsea_co2_mineralization_telemetry():
    response = client.get("/api/infrastructure/subsea-co2-mineralization/telemetry")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "OFFSHORE_BASALT_MINERALIZATION_ACTIVE"
    assert data["total_annual_capacity_mt"] >= 30.0
    assert data["reaction_kinetics_dissolution_months"] <= 6.0
    assert data["seismic_integrity_index"] >= 0.999
    assert data["permanence_guarantee_years"] >= 10000


def test_subsea_co2_mineralization_wells():
    response = client.get("/api/infrastructure/subsea-co2-mineralization/injection-wells")
    assert response.status_code == 200
    wells = response.json()
    assert isinstance(wells, list)
    assert len(wells) >= 4
    first = wells[0]
    assert "well_id" in first
    assert "depth_m" in first
    assert "flow_rate_t_per_h" in first


def test_subsea_co2_mineralization_inject():
    response = client.post(
        "/api/infrastructure/subsea-co2-mineralization/inject-co2",
        json={"well_id": "wellhead-reykjanes-ridge-01", "injected_tons": 5000.0},
    )
    assert response.status_code == 200
    receipt = response.json()
    assert receipt["success"] is True
    assert receipt["status"] == "BASALTIC_MINERALIZATION_SEALED"
    assert "CO2-INJ-" in receipt["receipt_id"]
    assert receipt["injected_co2_metric_tons"] == 5000.0
