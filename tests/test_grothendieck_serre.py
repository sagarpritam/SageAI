import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_grothendieck_serre_summary_and_vaults():
    res = client.get("/api/finance/grothendieck-serre-dao/summary")
    assert res.status_code == 200
    data = res.json()
    assert data["dao_id"] == "GROTHENDIECK-SERRE-DAO-01"
    assert data["total_staked_torsor_capital_quadrillion_usd"] >= 1650.0
    assert data["active_torsor_vaults"] >= 4

    vt_res = client.get("/api/finance/grothendieck-serre-dao/vaults")
    assert vt_res.status_code == 200
    vaults = vt_res.json()
    assert len(vaults) >= 4
    assert any(v["vault_id"] == "GROTHENDIECK-SERRE-CORE-ALPHA" for v in vaults)


def test_grothendieck_serre_stake():
    payload = {
        "vault_id": "GROTHENDIECK-SERRE-CORE-ALPHA",
        "stake_volume_quadrillion_usd": 50.0,
    }
    res = client.post(
        "/api/finance/grothendieck-serre-dao/stake",
        json=payload,
    )
    assert res.status_code == 200
    data = res.json()
    assert "TORSOR-STAKE-" in data["stake_id"]
    assert data["vault_id"] == "GROTHENDIECK-SERRE-CORE-ALPHA"
    assert data["status"] == "STAKED"
