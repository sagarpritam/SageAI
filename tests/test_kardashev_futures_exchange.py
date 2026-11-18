import pytest
from app.services.finance.kardashev_futures_exchange import KardashevFuturesExchangeService


@pytest.fixture
def service(tmp_path):
    ledger = tmp_path / "test_kex_ledger.json"
    return KardashevFuturesExchangeService(ledger_path=str(ledger))


def test_kardashev_exchange_summary(service):
    summary = service.get_summary()
    assert summary["exchange_id"] == "kardashev-futures-exchange-01"
    assert summary["status"] == "BASEL_V_ENERGY_DERIVATIVES_TRADING_ACTIVE"
    assert summary["total_open_interest_usd"] >= 50000000000.0
    assert summary["sol_flux_beaming_collateral_ratio_pct"] > 100.0


def test_kardashev_exchange_contracts_list(service):
    contracts = service.list_contracts()
    assert isinstance(contracts, list)


def test_kardashev_exchange_clear_trade(service):
    receipt = service.clear_trade(
        contract_id="kex-contract-dyson-01",
        contracts_count=1500,
    )
    assert receipt["success"] is True
    assert receipt["status"] == "KARDASHEV_TRADE_CLEARED"
    assert receipt["contracts_cleared"] == 1500
    assert receipt["settlement_usd"] > 0
    assert "trade_id" in receipt
