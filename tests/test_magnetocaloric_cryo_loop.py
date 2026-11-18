from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_magnetocaloric_cryo_telemetry():
    response = client.get("/api/infrastructure/magnetocaloric-cryo/telemetry")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "CONTINUOUS_ADR_SUBKELVIN_LOCKED"
    assert data["base_temperature_millikelvin"] <= 25.0
    assert data["supported_exascale_qubits"] >= 50000
    assert data["cryocooler_pue"] <= 1.015


def test_magnetocaloric_cryo_stages():
    response = client.get("/api/infrastructure/magnetocaloric-cryo/stages")
    assert response.status_code == 200
    stages = response.json()
    assert isinstance(stages, list)
    assert len(stages) >= 4
    first = stages[0]
    assert "stage_id" in first
    assert "temp_k" in first


def test_magnetocaloric_cryo_demagnetize():
    response = client.post(
        "/api/infrastructure/magnetocaloric-cryo/demagnetize",
        json={"stage_id": "cadr-stage-15mk-faa", "field_ramp_t_per_s": 0.25},
    )
    assert response.status_code == 200
    receipt = response.json()
    assert receipt["success"] is True
    assert receipt["status"] == "CADR_ENTROPY_REDUCED"
    assert receipt["base_temp_mk"] == 15.0
    assert "CADR-DEMAG-" in receipt["receipt_id"]
