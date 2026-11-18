import pytest
from app.services.security.tachyon_telemetry_array import TachyonTelemetryService


@pytest.fixture
def service(tmp_path):
    ledger = tmp_path / "test_tachyon_ledger.json"
    return TachyonTelemetryService(ledger_path=str(ledger))


def test_tachyon_telemetry_posture(service):
    posture = service.get_posture()
    assert posture["array_id"] == "tachyon-telemetry-array-01"
    assert posture["status"] == "SUPERLUMINAL_TELEMETRY_ENTANGLED"
    assert posture["effective_propagation_velocity_c"] >= 1000.0
    assert posture["entanglement_fidelity_pct"] >= 99.9


def test_tachyon_telemetry_nodes_list(service):
    nodes = service.list_nodes()
    assert isinstance(nodes, list)


def test_tachyon_telemetry_verify_link(service):
    receipt = service.verify_link(
        node_id="node-voyager-nexus-01",
        packets=65536,
    )
    assert receipt["success"] is True
    assert receipt["status"] == "TACHYON_LINK_VERIFIED"
    assert receipt["packets_verified"] == 65536
    assert receipt["fidelity_pct"] > 99.0
    assert "verification_id" in receipt
