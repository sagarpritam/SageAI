import pytest
from app.services.infrastructure.space_solar_rectenna_grid import SpaceSolarRectennaGridService


@pytest.fixture
def rectenna_service():
    return SpaceSolarRectennaGridService()


def test_get_telemetry(rectenna_service):
    tel = rectenna_service.get_telemetry()
    assert tel["grid_id"] == "sbsp-microwave-rectenna-mesh-01"
    assert tel["status"] == "GEOSTATIONARY_MICROWAVE_DOWNLINK_LOCKED"
    assert tel["orbital_solar_capacity_gw"] >= 10.0
    assert tel["downlink_frequency_ghz"] == 5.8
    assert tel["delivered_terrestrial_power_gw"] >= 8.0
    assert tel["active_rectenna_farms"] >= 6


def test_list_arrays(rectenna_service):
    arrays = rectenna_service.list_arrays()
    assert isinstance(arrays, list)
    assert len(arrays) >= 4
    array_ids = [a["array_id"] for a in arrays]
    assert "rectenna-mojave-alpha" in array_ids
    assert "rectenna-atacama-beta" in array_ids


def test_steer_beam(rectenna_service):
    res = rectenna_service.steer_beam("rectenna-mojave-alpha", phase_shift_deg=14.8)
    assert res["success"] is True
    assert res["receipt_id"].startswith("SBSP-STEER-")
    assert res["array_id"] == "rectenna-mojave-alpha"
    assert res["phase_shift_deg"] == 14.8
    assert res["status"] == "MICROWAVE_BEAM_VECTOR_OPTIMIZED"
