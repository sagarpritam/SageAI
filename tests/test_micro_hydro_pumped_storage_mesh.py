from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_micro_hydro_pumped_storage_telemetry():
    response = client.get("/api/infrastructure/micro-hydro-pumped-storage/telemetry")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "CLOSED_LOOP_PHES_DISPATCH_ACTIVE"
    assert data["total_installed_capacity_mw"] >= 1000.0
    assert data["hydraulic_head_meters"] >= 1000.0
    assert data["round_trip_efficiency_pct"] >= 80.0
    assert data["response_time_milliseconds"] <= 100.0


def test_micro_hydro_pumped_storage_facilities():
    response = client.get("/api/infrastructure/micro-hydro-pumped-storage/facilities")
    assert response.status_code == 200
    facilities = response.json()
    assert isinstance(facilities, list)
    assert len(facilities) >= 4
    first = facilities[0]
    assert "facility_id" in first
    assert "capacity_mw" in first
    assert "head_m" in first


def test_micro_hydro_pumped_storage_dispatch():
    response = client.post(
        "/api/infrastructure/micro-hydro-pumped-storage/dispatch-power",
        json={"facility_id": "phes-cavern-norway-01", "dispatch_mw": 300.0},
    )
    assert response.status_code == 200
    receipt = response.json()
    assert receipt["success"] is True
    assert receipt["status"] == "PHES_TRANSIENT_POWER_DISPATCHED"
    assert "PHES-DISP-" in receipt["receipt_id"]
    assert receipt["dispatch_mw"] == 300.0
