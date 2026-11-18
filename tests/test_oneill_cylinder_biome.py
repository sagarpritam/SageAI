import pytest
from app.services.infrastructure.oneill_cylinder_biome import ONeillCylinderBiomeService


@pytest.fixture
def service(tmp_path):
    ledger = tmp_path / "test_oneill_ledger.json"
    return ONeillCylinderBiomeService(ledger_path=str(ledger))


def test_oneill_cylinder_telemetry(service):
    tel = service.get_telemetry()
    assert tel["biome_system_id"] == "oneill-cylinder-biome-01"
    assert tel["status"] == "CENTRIFUGAL_BIOME_STABILIZED"
    assert tel["centrifugal_gravity_g"] > 0.9
    assert tel["cylinder_length_km"] >= 30.0


def test_oneill_cylinder_habitats_list(service):
    habitats = service.list_habitats()
    assert isinstance(habitats, list)


def test_oneill_cylinder_cycle_atmosphere(service):
    receipt = service.cycle_atmosphere(
        habitat_id="oneill-habitat-alpha-01",
        target_humidity_pct=48.5,
    )
    assert receipt["success"] is True
    assert receipt["status"] == "BIOME_ATMOSPHERE_CYCLED"
    assert receipt["target_humidity_pct"] == 48.5
    assert receipt["precipitation_volume_m3"] > 0
    assert "cycle_id" in receipt
