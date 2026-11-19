import pytest
from app.services.security.vacuum_birefringence_cloak import VacuumBirefringenceCloakService


@pytest.fixture
def service(tmp_path):
    ledger = tmp_path / "vacuum_birefringence_cloak_ledger.json"
    return VacuumBirefringenceCloakService(ledger_path=ledger)


def test_vacuum_birefringence_status_and_nodes(service):
    st = service.get_status()
    assert st["cloak_id"] == "VBCL-HEISENBERG-EULER-01"
    assert st["critical_schwinger_field_tesla"] > 0
    assert st["vacuum_birefringence_delta_n"] > 0
    assert st["radar_cross_section_attenuation_db"] < 0
    assert st["active_cloak_nodes"] == 4

    nodes = service.list_nodes()
    assert len(nodes) == 4
    assert nodes[0]["node_id"] == "VBCL-NODE-PRIME"
    assert nodes[0]["status"] == "VACUUM_POLARIZATION_LOCKED"


def test_modulate_polarization(service):
    event = service.modulate_polarization(
        node_id="VBCL-NODE-PRIME",
        target_field_tesla=2.75e9,
        delta_n=4.35e-10,
    )
    assert event["event_id"].startswith("VBCL-MOD-")
    assert event["status"] == "VACUUM_POLARIZATION_MODULATED"
    assert event["target_field_tesla"] == 2.75e9
    assert event["attenuation_achieved_db"] < -100.0
