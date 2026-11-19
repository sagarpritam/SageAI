import pytest
from app.services.finance.pbh_cluster_merger_dao import pbh_cluster_merger_service

def test_pbh_cluster_merger_summary_and_vaults():
    summary = pbh_cluster_merger_service.get_summary()
    assert summary["dao_id"] == "PBHM-CLUSTER-MERGER-01"
    assert summary["total_staked_merger_capital_quadrillion_usd"] >= 800.0
    assert summary["projected_annualized_yield_percent"] >= 28.0
    assert summary["active_merger_vaults"] >= 4

    vaults = pbh_cluster_merger_service.get_vaults()
    assert len(vaults) >= 4
    v_ids = [v["vault_id"] for v in vaults]
    assert "QCD-PHASE-SUB-SOLAR" in v_ids

def test_stake_pbh_cluster_merger_capital():
    receipt = pbh_cluster_merger_service.stake_capital(
        vault_id="QCD-PHASE-SUB-SOLAR",
        stake_volume_quadrillion_usd=40.0
    )
    assert receipt["stake_id"].startswith("PBHM-STAKE-")
    assert receipt["vault_id"] == "QCD-PHASE-SUB-SOLAR"
    assert receipt["staked_volume_quadrillion_usd"] == 40.0
    assert receipt["accrued_merger_yield_apy"] >= 28.0
    assert receipt["status"] == "PBH_MERGER_CAPITAL_STAKED"
