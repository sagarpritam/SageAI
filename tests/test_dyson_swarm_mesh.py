import pytest
from app.services.infrastructure.dyson_swarm_mesh import DysonSwarmService


@pytest.fixture
def service(tmp_path):
    ledger = tmp_path / "test_dyson_ledger.json"
    return DysonSwarmService(ledger_path=str(ledger))


def test_dyson_swarm_telemetry(service):
    tel = service.get_telemetry()
    assert tel["swarm_id"] == "dyson-swarm-mesh-01"
    assert tel["status"] == "CIRCUMSOLAR_BEAMING_SYNCHRONIZED"
    assert tel["total_harvested_power_petawatts"] >= 100.0
    assert tel["beamed_microwave_frequency_ghz"] == 140.0


def test_dyson_swarm_collectors_list(service):
    collectors = service.list_collectors()
    assert isinstance(collectors, list)


def test_dyson_swarm_beam_energy(service):
    receipt = service.beam_energy(
        collector_id="swarm-ring-inner-01",
        duration_seconds=3600.0,
    )
    assert receipt["success"] is True
    assert receipt["status"] == "MICROWAVE_ENERGY_BEAMED"
    assert receipt["energy_transferred_terajoules"] > 0
    assert "beam_id" in receipt
