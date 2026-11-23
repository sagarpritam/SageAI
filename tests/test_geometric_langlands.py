import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_geometric_langlands_summary_and_vaults():
    res = client.get("/api/finance/geometric-langlands-dao/summary")
    assert res.status_code == 200
    data = res.json()
    assert data["dao_id"] == "LANGLANDS-AUTOMORPHIC-DAO-01"
    assert data["total_staked_langlands_capital_quadrillion_usd"] >= 1700.0
    assert data["active_langlands_vaults"] >= 4

    vt_res = client.get("/api/finance/geometric-langlands-dao/vaults")
    assert vt_res.status_code == 200
    vaults = vt_res.json()
    assert len(vaults) >= 4
    assert any(v["vault_id"] == "LANGLANDS-AUTOMORPHIC-ALPHA" for v in vaults)


def test_geometric_langlands_stake():
    payload = {
        "vault_id": "LANGLANDS-AUTOMORPHIC-ALPHA",
        "stake_volume_quadrillion_usd": 50.0,
    }
    res = client.post(
        "/api/finance/geometric-langlands-dao/stake",
        json=payload,
    )
    assert res.status_code == 200
    data = res.json()
    assert "LANGLANDS-STAKE-" in data["stake_id"]
    assert data["vault_id"] == "LANGLANDS-AUTOMORPHIC-ALPHA"
    assert data["status"] == "STAKED"
