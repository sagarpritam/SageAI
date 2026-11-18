import pytest
from app.services.infrastructure.planetary_core_thermoelectric import PlanetaryCoreThermoelectricService


@pytest.fixture
def service(tmp_path):
    ledger = tmp_path / "test_geo_ledger.json"
    return PlanetaryCoreThermoelectricService(ledger_path=str(ledger))


def test_planetary_core_telemetry(service):
    tel = service.get_telemetry()
    assert tel["ring_system_id"] == "geothermal-core-ring-01"
    assert tel["status"] == "MANTLE_THERMOELECTRIC_INDUCTION_ACTIVE"
    assert tel["extracted_thermal_power_terawatts"] >= 40.0
    assert tel["operating_depth_km"] >= 30.0


def test_planetary_core_rings_list(service):
    rings = service.list_rings()
    assert isinstance(rings, list)


def test_planetary_core_harvest(service):
    receipt = service.harvest_core(
        ring_id="ring-moho-pacific-01",
        extraction_duration_hours=24.0,
    )
    assert receipt["success"] is True
    assert receipt["status"] == "CORE_GEOTHERMAL_ENERGY_HARVESTED"
    assert receipt["energy_harvested_terajoules"] > 0
    assert "harvest_id" in receipt
