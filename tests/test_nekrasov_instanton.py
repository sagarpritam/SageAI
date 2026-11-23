import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_nekrasov_instanton_summary_and_vaults():
    res = client.get(
        "/api/finance/nekrasov-instanton-dao/summary"
    )
    assert res.status_code == 200
    data = res.json()
    assert data["dao_id"] == "NEKRASOV-INSTANTON-DAO-01"
    assert data["total_staked_nekrasov_capital_quadrillion_usd"] >= 1550.0
    assert data["projected_annualized_yield_percent"] >= 60.0
    assert data["active_nekrasov_vaults"] >= 4

    vt_res = client.get(
        "/api/finance/nekrasov-instanton-dao/vaults"
    )
    assert vt_res.status_code == 200
    vaults = vt_res.json()
    assert len(vaults) >= 4
    assert any(v["vault_id"] == "NEKRASOV-OMEGA-CORE-ALPHA" for v in vaults)


def test_nekrasov_instanton_staking():
    payload = {
        "vault_id": "NEKRASOV-OMEGA-CORE-ALPHA",
        "stake_volume_quadrillion_usd": 50.0,
    }
    res = client.post(
        "/api/finance/nekrasov-instanton-dao/stake",
        json=payload,
    )
    assert res.status_code == 200
    data = res.json()
    assert "NEKRASOV-STAKE-" in data["stake_id"]
    assert data["vault_id"] == "NEKRASOV-OMEGA-CORE-ALPHA"
    assert data["staked_volume_quadrillion_usd"] == 50.0
