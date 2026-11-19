import pytest
from app.services.security.tachyon_anti_entropy_shield import TachyonAntiEntropyShieldService


@pytest.fixture
def service(tmp_path):
    ledger = tmp_path / "tachyon_anti_entropy_shield_ledger.json"
    return TachyonAntiEntropyShieldService(ledger_path=ledger)


def test_tachyon_anti_entropy_status_and_sectors(service):
    st = service.get_status()
    assert st["shield_id"] == "TAES-NONHERMITIAN-PT-01"
    assert st["pt_symmetry_breaking_threshold_gev"] > 0
    assert st["negative_entropy_rate_j_k_sec"] < 0
    assert st["active_shield_sectors"] == 4

    sectors = service.list_sectors()
    assert len(sectors) == 4
    assert sectors[0]["sector_id"] == "TAES-SECTOR-PRIME"
    assert sectors[0]["status"] == "PT_SYMMETRIC_UNBROKEN"


def test_quench_entropy(service):
    event = service.quench_entropy(
        sector_id="TAES-SECTOR-PRIME",
        quench_mode="NON_HERMITIAN_PT_SYMMETRIC",
        delta_entropy_j_k=-2.5e24,
    )
    assert event["event_id"].startswith("TAES-QNC-")
    assert event["status"] == "DECOHERENCE_QUENCHED_SECURE"
    assert event["delta_entropy_j_k"] == -2.5e24
