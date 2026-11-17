import pytest
from app.services.finance.algorithmic_dividend_pool import AlgorithmicDividendPoolService


@pytest.fixture
def temp_dividend_service(tmp_path):
    ledger = str(tmp_path / "test_dividend_ledger.json")
    return AlgorithmicDividendPoolService(ledger_path=ledger)


def test_dividend_pool_initialization(temp_dividend_service):
    pool = temp_dividend_service.get_pool()
    assert pool["total_pool_balance_usd"] >= 1000000.0
    assert pool["annualized_distribution_yield_pct"] > 5.0
    assert pool["sec_rule_144_compliance_status"] == "COMPLIANT_VOLUME_CAPPED"


def test_dividend_beneficiaries_listing(temp_dividend_service):
    beneficiaries = temp_dividend_service.get_beneficiaries()
    assert len(beneficiaries) >= 4
    total_pct = sum(b["equity_share_pct"] for b in beneficiaries)
    assert abs(total_pct - 100.0) < 0.1


def test_dividend_disburse(temp_dividend_service):
    receipt = temp_dividend_service.disburse_dividend(
        distribution_round="Q4-2026-REGULAR-DIVIDEND",
        disburse_amount_usd=250000.0,
    )
    assert receipt["disbursement_status"] == "DIVIDEND_WIRES_EXECUTED_CAP_TABLE_SETTLED"
    assert "SEAL-DIV-" in receipt["audit_verification_seal"]
    assert receipt["beneficiaries_settled_count"] == 4
    assert receipt["disburse_amount_usd"] == 250000.0

    # Ensure updated pool
    pool = temp_dividend_service.get_pool()
    assert pool["total_pool_balance_usd"] == 1600000.0
    assert pool["total_distributions_ytd_usd"] == 1000000.0
