import pytest
from app.services.finance.cosmic_neutrino_dex import CosmicNeutrinoDEXService


@pytest.fixture
def service(tmp_path):
    ledger = tmp_path / "cosmic_neutrino_dex_ledger.json"
    return CosmicNeutrinoDEXService(ledger_path=ledger)


def test_cosmic_neutrino_dex_summary_and_pools(service):
    summary = service.get_summary()
    assert summary["dex_id"] == "CNBD-RELIC-ARBITRAGE-01"
    assert summary["relic_neutrino_temp_kelvin"] == 1.95
    assert summary["neutrino_number_density_per_cm3"] == 336.0
    assert summary["total_dex_liquidity_quadrillion_usd"] == 425.0
    assert summary["active_arbitrage_pools"] == 4

    pools = service.list_pools()
    assert len(pools) == 4
    assert pools[0]["pool_id"] == "CNBD-POOL-PRIMORDIAL-01"
    assert pools[0]["status"] == "ACTIVE_LIQUIDITY_DEPTH"


def test_settle_arbitrage(service):
    tx = service.settle_arbitrage(
        pool_id="CNBD-POOL-PRIMORDIAL-01",
        arbitrage_volume_quadrillion_usd=12.0,
    )
    assert tx["tx_id"].startswith("CNBD-ARB-")
    assert tx["status"] == "NEUTRINO_ARBITRAGE_SETTLED_CONFIRMED"
    assert tx["arbitrage_volume_quadrillion_usd"] == 12.0
    assert tx["resulting_dex_liquidity_quadrillion_usd"] == 437.0

    summary = service.get_summary()
    assert summary["total_dex_liquidity_quadrillion_usd"] == 437.0
