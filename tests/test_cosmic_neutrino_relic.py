import pytest
from app.services.finance.cosmic_neutrino_relic_dao import cosmic_neutrino_relic_service

def test_cosmic_neutrino_relic_summary_and_vaults():
    summary = cosmic_neutrino_relic_service.get_summary()
    assert summary["dao_id"] == "CNBR-RELIC-NEUTRINO-01"
    assert summary["total_staked_relic_capital_quadrillion_usd"] >= 750.0
    assert summary["projected_annualized_yield_percent"] >= 25.0
    assert summary["active_relic_vaults"] >= 4

    vaults = cosmic_neutrino_relic_service.get_vaults()
    assert len(vaults) >= 4
    v_ids = [v["vault_id"] for v in vaults]
    assert "PRIMORDIAL-DECOUPLING-1S" in v_ids

def test_stake_cosmic_neutrino_relic_capital():
    receipt = cosmic_neutrino_relic_service.stake_capital(
        vault_id="PRIMORDIAL-DECOUPLING-1S",
        stake_volume_quadrillion_usd=35.0
    )
    assert receipt["stake_id"].startswith("CNBR-STAKE-")
    assert receipt["vault_id"] == "PRIMORDIAL-DECOUPLING-1S"
    assert receipt["staked_volume_quadrillion_usd"] == 35.0
    assert receipt["accrued_relic_yield_apy"] >= 25.0
    assert receipt["status"] == "RELIC_NEUTRINO_CAPITAL_STAKED"
