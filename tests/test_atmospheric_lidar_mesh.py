import pytest
from app.services.security.atmospheric_lidar_mesh import AtmosphericLidarMeshService


@pytest.fixture
def lidar_service():
    return AtmosphericLidarMeshService()


def test_get_posture(lidar_service):
    posture = lidar_service.get_posture()
    assert posture["system_id"] == "lidar-aerosol-compensator-mesh-01"
    assert posture["status"] == "ACTIVE_ATMOSPHERIC_ADAPTIVE_OPTICS_LOCKED"
    assert posture["guide_star_laser_wavelength_nm"] == 589.0
    assert posture["optical_turbulence_coherence_r0_cm"] > 15.0
    assert posture["atmospheric_strehl_ratio"] > 0.85
    assert posture["active_lidar_stations"] >= 10


def test_list_stations(lidar_service):
    stations = lidar_service.list_stations()
    assert isinstance(stations, list)
    assert len(stations) >= 4
    station_ids = [s["station_id"] for s in stations]
    assert "lidar-station-maunakea" in station_ids
    assert "lidar-station-paranal" in station_ids


def test_compensate_beam(lidar_service):
    res = lidar_service.compensate_beam("lidar-station-maunakea", deformable_actuators=4096)
    assert res["success"] is True
    assert res["receipt_id"].startswith("LIDAR-COMP-")
    assert res["station_id"] == "lidar-station-maunakea"
    assert res["deformable_actuators"] == 4096
    assert res["status"] == "ATMOSPHERIC_TURBULENCE_SUPPRESSED"
