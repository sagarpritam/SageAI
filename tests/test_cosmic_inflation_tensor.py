import pytest
from app.services.finance.cosmic_inflation_tensor_dao import cosmic_inflation_tensor_service

def test_cosmic_inflation_tensor_summary_and_vaults():
    summary = cosmic_inflation_tensor_service.get_summary()
    assert summary["dao_id"] == "CITM-PRIMORDIAL-B-MODE-01"
    assert summary["tensor_to_scalar_ratio_r"] == 0.024
    assert summary["total_staked_polarization_capital_quadrillion_usd"] >= 500.0
    assert summary["projected_annualized_yield_percent"] >= 25.0
    assert summary["active_polarization_vaults"] >= 4

    vaults = cosmic_inflation_tensor_service.get_vaults()
    assert len(vaults) >= 4
    v_ids = [v["vault_id"] for v in vaults]
    assert "CITM-VAULT-PRIMORDIAL-INFLATON" in v_ids

def test_stake_cosmic_inflation_polarization_capital():
    initial_summary = cosmic_inflation_tensor_service.get_summary()
    initial_total = initial_summary["total_staked_polarization_capital_quadrillion_usd"]

    receipt = cosmic_inflation_tensor_service.stake(
        vault_id="CITM-VAULT-PRIMORDIAL-INFLATON",
        stake_volume_quadrillion_usd=35.0
    )
    assert receipt["stake_id"].startswith("CITM-STAKE-")
    assert receipt["vault_id"] == "CITM-VAULT-PRIMORDIAL-INFLATON"
    assert receipt["staked_volume_quadrillion_usd"] == 35.0
    assert receipt["status"] == "POLARIZATION_CAPITAL_STAKED"

    new_summary = cosmic_inflation_tensor_service.get_summary()
    assert new_summary["total_staked_polarization_capital_quadrillion_usd"] == initial_total + 35.0
