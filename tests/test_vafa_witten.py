import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_vafa_witten_summary_and_vaults():
    res = client.get(
        "/api/finance/vafa-witten-dao/summary"
    )
    assert res.status_code == 200
    data = res.json()
    assert data["dao_id"] == "VAFA-WITTEN-DAO-01"
    assert data["total_staked_vafa_witten_capital_quadrillion_usd"] >= 1500.0
    assert data["projected_annualized_yield_percent"] >= 58.0
    assert data["active_vafa_witten_vaults"] >= 4

    vt_res = client.get(
        "/api/finance/vafa-witten-dao/vaults"
    )
    assert vt_res.status_code == 200
    vaults = vt_res.json()
    assert len(vaults) >= 4
    assert any(v["vault_id"] == "VAFA-WITTEN-CORE-ALPHA" for v in vaults)


def test_vafa_witten_staking():
    payload = {
        "vault_id": "VAFA-WITTEN-CORE-ALPHA",
        "stake_volume_quadrillion_usd": 50.0,
    }
    res = client.post(
        "/api/finance/vafa-witten-dao/stake",
        json=payload,
    )
    assert res.status_code == 200
    data = res.json()
    assert "VAFA-STAKE-" in data["stake_id"]
    assert data["vault_id"] == "VAFA-WITTEN-CORE-ALPHA"
    assert data["staked_volume_quadrillion_usd"] == 50.0
