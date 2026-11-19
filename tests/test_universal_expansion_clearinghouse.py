import pytest
from app.services.finance.universal_expansion_clearinghouse import UniversalExpansionClearinghouseService


@pytest.fixture
def service(tmp_path):
    ledger = tmp_path / "universal_expansion_clearinghouse_ledger.json"
    return UniversalExpansionClearinghouseService(ledger_path=ledger)


def test_universal_expansion_summary_and_tranches(service):
    sum_data = service.get_summary()
    assert sum_data["clearinghouse_id"] == "UEPC-HUBBLE-DECEL-01"
    assert sum_data["hubble_constant_km_s_mpc"] == 67.4
    assert sum_data["dark_energy_equation_of_state_w"] < 0
    assert sum_data["total_securitized_expansion_capital_quadrillion_usd"] == 340.0
    assert sum_data["active_derivative_tranches"] == 4

    tranches = service.list_tranches()
    assert len(tranches) == 4
    assert tranches[0]["tranche_id"] == "UEPC-TRANCHE-HUBBLE-01"
    assert tranches[0]["status"] == "ACTIVE_COLLATERALIZED"


def test_auction_derivatives(service):
    event = service.auction_derivatives(
        tranche_id="UEPC-TRANCHE-HUBBLE-01",
        capital_quadrillion_usd=15.0,
    )
    assert event["auction_id"].startswith("AUC-EXP-")
    assert event["status"] == "EXPANSION_DERIVATIVES_SETTLED_CLEARED"
    assert event["allocated_capital_quadrillion_usd"] == 15.0
    assert event["resulting_securitized_total_quadrillion_usd"] == 355.0

    sum_data = service.get_summary()
    assert sum_data["total_securitized_expansion_capital_quadrillion_usd"] == 355.0
