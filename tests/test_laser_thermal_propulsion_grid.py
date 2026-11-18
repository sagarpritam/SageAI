import pytest
from app.services.infrastructure.laser_thermal_propulsion_grid import LaserThermalPropulsionService


@pytest.fixture
def propulsion_service(tmp_path):
    test_ledger = tmp_path / "test_laser_propulsion_ledger.json"
    return LaserThermalPropulsionService(ledger_path=str(test_ledger))


def test_propulsion_telemetry_initialization(propulsion_service):
    tel = propulsion_service.get_telemetry()
    assert tel["propulsion_highway_id"] == "laser-thermal-propulsion-highway-01"
    assert tel["status"] == "BEAM_POWERED_ORBITAL_LAUNCH_ACTIVE"
    assert tel["aggregate_beamed_power_gigawatts"] >= 5.0
    assert tel["launcher_specific_impulse_seconds"] >= 1000.0
    assert tel["payload_to_leo_cost_usd_per_kg"] <= 100.0


def test_propulsion_arrays_listing(propulsion_service):
    arrays = propulsion_service.list_arrays()
    assert isinstance(arrays, list)


def test_beam_propulsion(propulsion_service):
    res = propulsion_service.beam_propulsion(
        array_id="laser-array-atacama-01",
        payload_tons=22.5,
    )
    assert res["success"] is True
    assert res["status"] == "ORBITAL_INSERTION_SUCCESSFUL"
    assert "BEAM-PROP-" in res["receipt_id"]
    assert res["beamed_power_gw"] >= 1.0
    assert res["specific_impulse_s"] >= 1000.0
