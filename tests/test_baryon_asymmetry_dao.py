import pytest
from app.services.finance.baryon_asymmetry_dao import baryon_asymmetry_service

def test_baryon_asymmetry_dao_summary_and_vaults():
    summary = baryon_asymmetry_service.get_summary()
    assert summary["dao_id"] == "BAID-PRIMORDIAL-LEPTOGENESIS-01"
    assert summary["baryon_to_photon_ratio_eta_b"] > 0
    assert summary["total_staked_inflationary_capital_quadrillion_usd"] >= 500.0
    assert summary["projected_annualized_yield_percent"] >= 20.0
    assert summary["active_baryogenesis_vaults"] >= 4

    vaults = baryon_asymmetry_service.get_vaults()
    assert len(vaults) >= 4
    v_ids = [v["vault_id"] for v in vaults]
    assert "BAID-VAULT-THERMAL-LEPTOGENESIS" in v_ids

def test_stake_inflationary_capital():
    initial_summary = baryon_asymmetry_service.get_summary()
    initial_total = initial_summary["total_staked_inflationary_capital_quadrillion_usd"]

    receipt = baryon_asymmetry_service.stake(
        vault_id="BAID-VAULT-THERMAL-LEPTOGENESIS",
        stake_volume_quadrillion_usd=25.0
    )
    assert receipt["stake_id"].startswith("BAID-STAKE-")
    assert receipt["vault_id"] == "BAID-VAULT-THERMAL-LEPTOGENESIS"
    assert receipt["staked_volume_quadrillion_usd"] == 25.0
    assert receipt["status"] == "INFLATIONARY_CAPITAL_STAKED"

    new_summary = baryon_asymmetry_service.get_summary()
    assert new_summary["total_staked_inflationary_capital_quadrillion_usd"] == initial_total + 25.0
