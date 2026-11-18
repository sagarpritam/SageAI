import pytest
from app.services.security.casimir_vacuum_entropy_beacon import CasimirVacuumEntropyService


@pytest.fixture
def casimir_service(tmp_path):
    test_ledger = tmp_path / "test_casimir_ledger.json"
    return CasimirVacuumEntropyService(ledger_path=str(test_ledger))


def test_casimir_posture_initialization(casimir_service):
    posture = casimir_service.get_posture()
    assert posture["beacon_system_id"] == "casimir-vacuum-entropy-beacon-01"
    assert posture["status"] == "ZERO_POINT_FLUCTUATION_HARVESTING_ACTIVE"
    assert posture["entropy_sampling_rate_gbps"] >= 100.0
    assert posture["quantum_indeterminacy_purity_pct"] >= 99.99
    assert posture["active_microcavity_dies"] >= 16


def test_casimir_cavities_listing(casimir_service):
    cavities = casimir_service.list_cavities()
    assert isinstance(cavities, list)


def test_sample_casimir_entropy(casimir_service):
    res = casimir_service.sample_entropy(
        cavity_id="casimir-die-zurich-01",
        bits=8192,
    )
    assert res["success"] is True
    assert res["status"] == "VACUUM_ENTROPY_HARVESTED"
    assert "CASIMIR-SMP-" in res["receipt_id"]
    assert res["entropy_bits_sampled"] == 8192
    assert res["quantum_entropy_hash"].startswith("0X")
