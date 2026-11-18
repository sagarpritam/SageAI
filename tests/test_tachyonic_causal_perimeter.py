import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.services.security.tachyonic_causal_perimeter import TachyonicCausalPerimeterService

client = TestClient(app)


def test_tachyonic_causal_perimeter_service():
    service = TachyonicCausalPerimeterService()
    posture = service.get_perimeter_posture()
    assert posture["perimeter_id"] == "TCP-MILKYWAY-CORE-SEC"
    assert posture["causal_consistency_index_pct"] >= 99.99
    assert posture["chronoclasm_dampening_readiness_pct"] >= 99.0

    detectors = service.get_detector_arrays()
    assert len(detectors) >= 4

    receipt = service.suppress_causal_anomaly(
        array_id="TCP-SGR-01",
        anomaly_type="Closed Timelike Curve Metric Perturbation",
        dampening_energy_terajoules=650.0,
    )
    assert receipt["event_id"].startswith("MIT-CAUSAL-")
    assert receipt["status"] == "SUPPRESSED_NEUTRALIZED"
    assert receipt["dampening_energy_terajoules"] == 650.0


def test_tachyonic_causal_perimeter_api_endpoints():
    res_status = client.get("/api/security/tachyonic-causal-perimeter/status")
    assert res_status.status_code == 200
    assert res_status.json()["perimeter_id"] == "TCP-MILKYWAY-CORE-SEC"

    res_det = client.get("/api/security/tachyonic-causal-perimeter/detectors")
    assert res_det.status_code == 200
    assert len(res_det.json()) >= 4

    res_sup = client.post(
        "/api/security/tachyonic-causal-perimeter/suppress-anomaly",
        json={
            "array_id": "TCP-SGR-01",
            "anomaly_type": "Closed Timelike Curve Metric Perturbation",
            "dampening_energy_terajoules": 500.0,
        },
    )
    assert res_sup.status_code == 200
    data = res_sup.json()
    assert data["event_id"].startswith("MIT-CAUSAL-")
    assert data["status"] == "SUPPRESSED_NEUTRALIZED"
