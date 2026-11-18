import pytest
from app.services.security.terahertz_stealth_radar_aperture import TerahertzStealthRadarService


@pytest.fixture
def radar_service():
    return TerahertzStealthRadarService()


def test_get_posture(radar_service):
    posture = radar_service.get_posture()
    assert posture["system_id"] == "thz-metamaterial-counter-stealth-01"
    assert posture["status"] == "QUANTUM_TERAHERTZ_SURVEILLANCE_ACTIVE"
    assert posture["spatial_resolution_submillimeter_mm"] < 1.0
    assert posture["synthetic_aperture_scan_radius_km"] >= 400.0
    assert posture["active_radar_apertures"] >= 10


def test_list_apertures(radar_service):
    apertures = radar_service.list_apertures()
    assert isinstance(apertures, list)
    assert len(apertures) >= 4
    aperture_ids = [a["aperture_id"] for a in apertures]
    assert "thz-aperture-thule" in aperture_ids
    assert "thz-aperture-guam" in aperture_ids


def test_scan_airspace(radar_service):
    res = radar_service.scan_airspace("thz-aperture-thule", scan_sector="Arctic High-Latitude Ingress Corridor")
    assert res["success"] is True
    assert res["receipt_id"].startswith("THZ-SCAN-")
    assert res["aperture_id"] == "thz-aperture-thule"
    assert res["targets_de_cloaked"] > 0
    assert res["status"] == "COUNTER_STEALTH_APERTURE_ENGAGED"
