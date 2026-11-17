import pytest
from app.services.finance.mna_vdr_cleanroom import MnaVdrCleanroomService


@pytest.fixture
def temp_mna_service(tmp_path):
    ledger = str(tmp_path / "test_mna_ledger.json")
    return MnaVdrCleanroomService(ledger_path=ledger)


def test_mna_overview_initialization(temp_mna_service):
    overview = temp_mna_service.get_overview()
    assert "$180M" in overview["target_valuation_range"]
    assert overview["current_arr_usd"] > 10000000
    assert overview["cleanroom_session_status"] == "ACTIVE_EPHEMERAL_WATERMARKED"
    assert overview["ip_merkle_root"].startswith("0x")


def test_mna_acquirers_listing(temp_mna_service):
    acquirers = temp_mna_service.get_acquirers()
    assert len(acquirers) >= 4
    cisco = next(a for a in acquirers if "CISCO" in a["id"])
    assert cisco["tier"] == "Strategic Tier-1"
    assert cisco["nda_status"] == "FULLY_EXECUTED_MUTUAL"


def test_mna_seal_cleanroom_disclosure(temp_mna_service):
    receipt = temp_mna_service.seal_cleanroom_disclosure(
        acquirer_id="ACQ-CISCO-CORP-DEV",
        access_level="LEVEL_4_FULL_ALGO_AUDIT",
        validity_hours=72,
    )
    assert receipt["cleanroom_status"] == "SEALED_EPHEMERAL_TOKEN_ISSUED"
    assert "SEAL-MNA-" in receipt["audit_compliance_seal"]
    assert receipt["validity_hours"] == 72
    assert receipt["ephemeral_watermark_hash"].startswith("WM-")

    # Verify acquirer clearance was updated
    acquirers = temp_mna_service.get_acquirers()
    cisco = next(a for a in acquirers if "CISCO" in a["id"])
    assert cisco["cleanroom_clearance"] == "LEVEL_4_FULL_ALGO_AUDIT"
