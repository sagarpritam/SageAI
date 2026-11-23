import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_drinfeld_center_summary_and_vaults():
    res = client.get("/api/finance/drinfeld-center-dao/summary")
    assert res.status_code == 200
    data = res.json()
    assert data["dao_id"] == "DRINFELD-CENTER-DAO-01"
    assert data["total_staked_drinfeld_capital_quadrillion_usd"] >= 1800.0
    assert data["projected_annualized_yield_percent"] >= 67.0
    assert data["active_drinfeld_vaults"] >= 4

    vt_res = client.get("/api/finance/drinfeld-center-dao/vaults")
    assert vt_res.status_code == 200
    vaults = vt_res.json()
    assert len(vaults) >= 4
    assert any(v["vault_id"] == "DRINFELD-CENTER-ALPHA" for v in vaults)


def test_drinfeld_center_stake():
    payload = {
        "vault_id": "DRINFELD-CENTER-ALPHA",
        "stake_amount_quadrillion_usd": 50.0,
    }
    res = client.post("/api/finance/drinfeld-center-dao/stake", json=payload)
    assert res.status_code == 200
    data = res.json()
    assert "DRINFELD-STAKE-" in data["stake_id"]
    assert data["vault_id"] == "DRINFELD-CENTER-ALPHA"
    assert data["staked_volume_quadrillion_usd"] == 50.0
    assert data["status"] == "CAPITAL_STAKED"
