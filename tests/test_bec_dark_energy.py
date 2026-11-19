import pytest
from app.services.finance.bec_dark_energy_dao import bec_dark_energy_service

def test_bec_dark_energy_summary_and_vaults():
    summary = bec_dark_energy_service.get_summary()
    assert summary["dao_id"] == "BECDE-AXION-SUPERFLUID-01"
    assert summary["total_staked_superfluid_capital_quadrillion_usd"] >= 700.0
    assert summary["projected_annualized_yield_percent"] >= 25.0
    assert summary["active_condensate_vaults"] >= 4

    vaults = bec_dark_energy_service.get_vaults()
    assert len(vaults) >= 4
    v_ids = [v["vault_id"] for v in vaults]
    assert "FUZZY-AXION-SOLITON-CORE" in v_ids

def test_stake_bec_dark_energy_capital():
    receipt = bec_dark_energy_service.stake_capital(
        vault_id="FUZZY-AXION-SOLITON-CORE",
        stake_volume_quadrillion_usd=30.0
    )
    assert receipt["stake_id"].startswith("BECDE-STAKE-")
    assert receipt["vault_id"] == "FUZZY-AXION-SOLITON-CORE"
    assert receipt["staked_volume_quadrillion_usd"] == 30.0
    assert receipt["accrued_superfluid_yield_apy"] >= 25.0
    assert receipt["status"] == "SUPERFLUID_CAPITAL_STAKED"
