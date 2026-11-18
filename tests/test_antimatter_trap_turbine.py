import pytest
from app.services.infrastructure.antimatter_trap_turbine import AntimatterTrapTurbineService


@pytest.fixture
def antimatter_service():
    return AntimatterTrapTurbineService()


def test_get_telemetry(antimatter_service):
    tel = antimatter_service.get_telemetry()
    assert tel["facility_id"] == "penning-antimatter-microfusion-01"
    assert tel["status"] == "CRYOGENIC_PENNING_TRAP_CONFINEMENT_NOMINAL"
    assert tel["positron_storage_capacity"] >= 1e12
    assert tel["trap_magnetic_field_tesla"] >= 8.0
    assert tel["microfusion_peak_power_gw"] >= 2.0
    assert tel["net_power_efficiency_pct"] > 95.0


def test_list_traps(antimatter_service):
    traps = antimatter_service.list_traps()
    assert isinstance(traps, list)
    assert len(traps) >= 4
    trap_ids = [t["trap_id"] for t in traps]
    assert "penning-trap-alpha-cern" in trap_ids
    assert "penning-trap-beta-fermi" in trap_ids


def test_pulse_turbine(antimatter_service):
    res = antimatter_service.pulse_turbine("penning-trap-alpha-cern", positron_annihilation_count=1500000000.0)
    assert res["success"] is True
    assert res["receipt_id"].startswith("ANTIMATTER-PULSE-")
    assert res["trap_id"] == "penning-trap-alpha-cern"
    assert res["peak_power_gw"] == 2.45
    assert res["status"] == "MICROFUSION_TURBINE_PEAK_SHAVED"
