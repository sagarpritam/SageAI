import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_osv_topological_summary_and_vaults():
    res = client.get(
        "/api/finance/osv-topological-dao/summary"
    )
    assert res.status_code == 200
    data = res.json()
    assert data["dao_id"] == "OSV-TOPOLOGICAL-DAO-01"
    assert data["total_staked_osv_capital_quadrillion_usd"] >= 1450.0
    assert data["projected_annualized_yield_percent"] >= 56.0
    assert data["active_osv_vaults"] >= 4

    vt_res = client.get(
        "/api/finance/osv-topological-dao/vaults"
    )
    assert vt_res.status_code == 200
    vaults = vt_res.json()
    assert len(vaults) >= 4
    assert any(v["vault_id"] == "OSV-PARTITION-FUNCTION-CORE" for v in vaults)


def test_osv_topological_staking():
    payload = {
        "vault_id": "OSV-PARTITION-FUNCTION-CORE",
        "stake_volume_quadrillion_usd": 50.0,
    }
    res = client.post(
        "/api/finance/osv-topological-dao/stake",
        json=payload,
    )
    assert res.status_code == 200
    data = res.json()
    assert "OSV-STAKE-" in data["stake_id"]
    assert data["vault_id"] == "OSV-PARTITION-FUNCTION-CORE"
    assert data["staked_volume_quadrillion_usd"] == 50.0
