import pytest
from app.services.infrastructure.quantum_foam_fabric import QuantumFoamFabricService


@pytest.fixture
def service(tmp_path):
    ledger = tmp_path / "quantum_foam_fabric_ledger.json"
    return QuantumFoamFabricService(ledger_path=ledger)


def test_quantum_foam_telemetry_and_nodes(service):
    tel = service.get_telemetry()
    assert tel["fabric_id"] == "QFWF-WHEELER-PLNK-01"
    assert tel["planck_length_meters"] > 0
    assert tel["quantum_foam_density_g_cm3"] > 0
    assert tel["active_micro_wormhole_nodes"] == 4

    nodes = service.list_nodes()
    assert len(nodes) == 4
    assert nodes[0]["node_id"] == "QFWF-NODE-ALPHA"
    assert nodes[0]["status"] == "FOAM_TOPOLOGY_COHERENT"


def test_stabilize_throat(service):
    event = service.stabilize_throat(
        node_id="QFWF-NODE-ALPHA",
        target_flux_yotta_qbits=650.0,
        flux_stabilization_planck=1.45,
    )
    assert event["event_id"].startswith("QFWF-EVT-")
    assert event["status"] == "THROAT_TOPOLOGICALLY_STABILIZED"
    assert event["target_flux_yotta_qbits"] == 650.0

    nodes = service.list_nodes()
    alpha = next(n for n in nodes if n["node_id"] == "QFWF-NODE-ALPHA")
    assert alpha["flux_throughput_yotta_qbits"] == 650.0
