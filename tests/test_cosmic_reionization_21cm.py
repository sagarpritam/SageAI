import pytest
from app.services.finance.cosmic_reionization_21cm_dao import cosmic_reionization_service

def test_cosmic_reionization_summary_and_vaults():
    summary = cosmic_reionization_service.get_summary()
    assert summary["dao_id"] == "CR21-EPOCH-REIONIZATION-01"
    assert summary["spin_temperature_kelvin"] > 0
    assert summary["total_staked_cosmic_dawn_capital_quadrillion_usd"] >= 500.0
    assert summary["projected_annualized_yield_percent"] >= 20.0
    assert summary["active_reionization_vaults"] >= 4

    vaults = cosmic_reionization_service.get_vaults()
    assert len(vaults) >= 4
    v_ids = [v["vault_id"] for v in vaults]
    assert "CR21-VAULT-WOUTHUYSEN-FIELD" in v_ids

def test_stake_cosmic_reionization_capital():
    initial_summary = cosmic_reionization_service.get_summary()
    initial_total = initial_summary["total_staked_cosmic_dawn_capital_quadrillion_usd"]

    receipt = cosmic_reionization_service.stake(
        vault_id="CR21-VAULT-WOUTHUYSEN-FIELD",
        stake_volume_quadrillion_usd=30.0
    )
    assert receipt["stake_id"].startswith("CR21-STAKE-")
    assert receipt["vault_id"] == "CR21-VAULT-WOUTHUYSEN-FIELD"
    assert receipt["staked_volume_quadrillion_usd"] == 30.0
    assert receipt["status"] == "COSMIC_DAWN_CAPITAL_STAKED"

    new_summary = cosmic_reionization_service.get_summary()
    assert new_summary["total_staked_cosmic_dawn_capital_quadrillion_usd"] == initial_total + 30.0
