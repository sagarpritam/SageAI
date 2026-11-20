import pytest
from app.services.finance.hawking_evaporation_dao import hawking_evaporation_dao

def test_hawking_evaporation_summary():
    summary = hawking_evaporation_dao.get_summary()
    assert summary["dao_id"] == "HAWKING-EVAPORATION-DAO-01"
    assert summary["total_staked_evaporation_capital_quadrillion_usd"] == 1100.0
    assert summary["projected_annualized_yield_percent"] >= 42.0
    assert summary["active_evaporation_vaults"] >= 4

def test_hawking_evaporation_stake():
    receipt = hawking_evaporation_dao.stake(
        vault_id="HAWKING-TEMPERATURE-CORE",
        stake_volume_quadrillion_usd=65.0
    )
    assert receipt["stake_id"].startswith("HAWKING-STAKE-")
    assert receipt["vault_id"] == "HAWKING-TEMPERATURE-CORE"
    assert receipt["staked_volume_quadrillion_usd"] == 65.0
    assert receipt["status"] == "EVAPORATION_CAPITAL_STAKED"
