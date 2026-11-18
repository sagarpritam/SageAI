import pytest
from app.services.security.warp_metric_perimeter import WarpMetricPerimeterService


@pytest.fixture
def service(tmp_path):
    ledger = tmp_path / "test_warp_ledger.json"
    return WarpMetricPerimeterService(ledger_path=str(ledger))


def test_warp_perimeter_posture(service):
    posture = service.get_posture()
    assert posture["perimeter_id"] == "warp-perimeter-guard-01"
    assert posture["status"] == "METRIC_DISTORTION_DETECTION_ACTIVE"
    assert posture["perimeter_radius_km"] >= 800000.0
    assert posture["cloaked_singularity_detection_ratio"] > 0.99


def test_warp_perimeter_sensors_list(service):
    sensors = service.list_sensors()
    assert isinstance(sensors, list)


def test_warp_perimeter_scan_distortion(service):
    receipt = service.scan_distortion(
        sensor_id="sensor-lagrange-l1-01",
        target_radius_km=750000.0,
    )
    assert receipt["success"] is True
    assert receipt["status"] == "WARP_METRIC_DISTORTION_SCANNED"
    assert receipt["target_radius_km"] == 750000.0
    assert receipt["anomaly_confidence_pct"] > 99.0
    assert "scan_id" in receipt
