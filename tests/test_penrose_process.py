import pytest
from app.services.finance.penrose_process_dao import penrose_process_dao

def test_penrose_process_summary():
    summary = penrose_process_dao.get_summary()
    assert summary["dao_id"] == "PENROSE-PROCESS-DAO-01"
    assert summary["total_staked_ergosphere_capital_quadrillion_usd"] == 1050.0
    assert summary["projected_annualized_yield_percent"] >= 39.5
    assert summary["active_ergosphere_vaults"] >= 4

def test_penrose_process_stake():
    receipt = penrose_process_dao.stake(
        vault_id="PENROSE-ERGOSPHERE-CORE",
        stake_volume_quadrillion_usd=60.0
    )
    assert receipt["stake_id"].startswith("PENROSE-STAKE-")
    assert receipt["vault_id"] == "PENROSE-ERGOSPHERE-CORE"
    assert receipt["staked_volume_quadrillion_usd"] == 60.0
    assert receipt["status"] == "ERGOSPHERE_CAPITAL_STAKED"
