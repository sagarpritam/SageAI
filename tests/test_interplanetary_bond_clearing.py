import pytest
from app.services.finance.interplanetary_bond_clearing import InterplanetaryBondClearingService


@pytest.fixture
def service(tmp_path):
    ledger = tmp_path / "test_bond_ledger.json"
    return InterplanetaryBondClearingService(ledger_path=str(ledger))


def test_interplanetary_bond_summary(service):
    summary = service.get_summary()
    assert summary["clearinghouse_id"] == "interplanetary-bond-clearinghouse-01"
    assert summary["status"] == "INTERPLANETARY_SOVEREIGN_DEBT_ACTIVE"
    assert summary["total_issued_bonds_usd"] >= 20000000000.0
    assert summary["lunar_isotope_collateral_ratio_pct"] > 100.0


def test_interplanetary_bond_tranches_list(service):
    tranches = service.list_tranches()
    assert isinstance(tranches, list)


def test_interplanetary_bond_issue_cds(service):
    receipt = service.issue_cds(
        tranche_id="bond-tranche-luna-01",
        notional_usd=150000000.0,
        spread_bps=19.2,
    )
    assert receipt["success"] is True
    assert receipt["status"] == "INTERPLANETARY_CDS_SEALED"
    assert receipt["notional_insured_usd"] == 150000000.0
    assert receipt["spread_bps"] == 19.2
    assert "cds_id" in receipt
