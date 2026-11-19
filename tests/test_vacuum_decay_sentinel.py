import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.services.security.vacuum_decay_sentinel import VacuumDecaySentinelService

client = TestClient(app)


def test_vacuum_decay_sentinel_service():
    service = VacuumDecaySentinelService()
    posture = service.get_sentinel_posture()
    assert posture["sentinel_id"] == "SENTINEL-VACUUM-DECAY-01"
    assert posture["metastability_confidence_pct"] >= 99.99
    assert posture["sub_planckian_barrier_gev"] >= 1.0e18

    detectors = service.get_bubble_detectors()
    assert len(detectors) >= 4

    receipt = service.quench_bubble_nucleation(
        detector_id="VDS-CORE-01",
        quench_field_intensity_gev=45000.0,
    )
    assert receipt["containment_id"].startswith("CNT-VAC-")
    assert receipt["status"] == "BUBBLE_NUCLEATION_QUENCHED"
    assert receipt["quench_field_intensity_gev"] == 45000.0


def test_vacuum_decay_sentinel_api_endpoints():
    res_stat = client.get("/api/security/vacuum-decay-sentinel/status")
    assert res_stat.status_code == 200
    assert res_stat.json()["sentinel_id"] == "SENTINEL-VACUUM-DECAY-01"

    res_det = client.get("/api/security/vacuum-decay-sentinel/detectors")
    assert res_det.status_code == 200
    assert len(res_det.json()) >= 4

    res_qn = client.post(
        "/api/security/vacuum-decay-sentinel/quench",
        json={
            "detector_id": "VDS-CORE-01",
            "quench_field_intensity_gev": 30000.0,
        },
    )
    assert res_qn.status_code == 200
    data = res_qn.json()
    assert data["containment_id"].startswith("CNT-VAC-")
    assert data["status"] == "BUBBLE_NUCLEATION_QUENCHED"
