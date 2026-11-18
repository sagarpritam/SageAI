import pytest
from app.services.finance.interstellar_currency_mint import InterstellarCurrencyMintService


@pytest.fixture
def service(tmp_path):
    ledger = tmp_path / "test_mint_ledger.json"
    return InterstellarCurrencyMintService(ledger_path=str(ledger))


def test_interstellar_currency_summary(service):
    summary = service.get_summary()
    assert summary["mint_id"] == "isrc-algorithmic-mint-01"
    assert summary["status"] == "ENERGY_BACKED_ISRC_STANDARD_ACTIVE"
    assert summary["total_circulating_isrc"] >= 500000000.0
    assert summary["sol_flux_beaming_reserve_gw"] >= 50000.0


def test_interstellar_currency_reserves_list(service):
    reserves = service.list_reserves()
    assert isinstance(reserves, list)


def test_interstellar_currency_mint(service):
    receipt = service.mint_currency(
        vault_id="isrc-vault-sol-01",
        amount_isrc=2000000.0,
    )
    assert receipt["success"] is True
    assert receipt["status"] == "ISRC_CURRENCY_MINTED"
    assert receipt["minted_isrc"] == 2000000.0
    assert receipt["settlement_usd"] > 0
    assert "mint_id" in receipt
