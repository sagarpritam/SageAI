import pytest
from app.services.finance.holo_screening_dao import holo_screening_dao

def test_holo_screening_summary():
    summary = holo_screening_dao.get_summary()
    assert summary["dao_id"] == "HOLO-SCREENING-DAO-01"
    assert summary["total_staked_entropic_capital_quadrillion_usd"] == 1150.0
    assert summary["projected_annualized_yield_percent"] >= 44.5
    assert summary["active_screen_vaults"] >= 4

def test_holo_screening_stake():
    receipt = holo_screening_dao.stake(
        vault_id="VERLINDE-ENTROPIC-FORCE-CORE",
        stake_volume_quadrillion_usd=70.0
    )
    assert receipt["stake_id"].startswith("HOLO-STAKE-")
    assert receipt["vault_id"] == "VERLINDE-ENTROPIC-FORCE-CORE"
    assert receipt["staked_volume_quadrillion_usd"] == 70.0
    assert receipt["status"] == "ENTROPIC_GRAVITY_CAPITAL_STAKED"
