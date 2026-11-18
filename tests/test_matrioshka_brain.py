import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.services.infrastructure.matrioshka_brain_computation import MatrioshkaBrainService

client = TestClient(app)


def test_matrioshka_brain_service():
    service = MatrioshkaBrainService()
    telemetry = service.get_telemetry()
    assert telemetry["brain_id"] == "matrioshka-brain-sol-01"
    assert telemetry["total_computational_capacity_flops"] >= 1.0e42
    assert telemetry["landauer_energy_efficiency_pct"] >= 99.9

    shells = service.list_shells()
    assert len(shells) >= 4

    receipt = service.dispatch_compute(shell_id="shell-tier-1-inner", flops_allocated_yotta=250.0)
    assert receipt["success"] is True
    assert receipt["status"] == "MATRIOSHKA_COMPUTATION_DISPATCHED"
    assert receipt["optical_qubits_engaged"] >= 200000


def test_matrioshka_brain_api_endpoints():
    res_tel = client.get("/api/infrastructure/matrioshka-brain/telemetry")
    assert res_tel.status_code == 200
    assert res_tel.json()["brain_id"] == "matrioshka-brain-sol-01"

    res_shl = client.get("/api/infrastructure/matrioshka-brain/shells")
    assert res_shl.status_code == 200
    assert len(res_shl.json()) >= 4

    res_dsp = client.post(
        "/api/infrastructure/matrioshka-brain/dispatch-compute",
        json={"shell_id": "shell-tier-1-inner", "flops_allocated_yotta": 250.0},
    )
    assert res_dsp.status_code == 200
    data_dsp = res_dsp.json()
    assert data_dsp["success"] is True
    assert data_dsp["status"] == "MATRIOSHKA_COMPUTATION_DISPATCHED"
