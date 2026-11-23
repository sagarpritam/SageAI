import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_donaldson_thomas_summary_and_vaults():
    res = client.get("/api/finance/donaldson-thomas-dao/summary")
    assert res.status_code == 200
    data = res.json()
    assert data["dao_id"] == "DONALDSON-THOMAS-DAO-01"
    assert data["total_staked_dt_capital_quadrillion_usd"] >= 1600.0
    assert data["active_dt_vaults"] >= 4

    vt_res = client.get("/api/finance/donaldson-thomas-dao/vaults")
    assert vt_res.status_code == 200
    vaults = vt_res.json()
    assert len(vaults) >= 4
    assert any(v["vault_id"] == "DONALDSON-THOMAS-CORE-ALPHA" for v in vaults)


def test_donaldson_thomas_stake():
    payload = {
        "vault_id": "DONALDSON-THOMAS-CORE-ALPHA",
        "stake_volume_quadrillion_usd": 50.0,
    }
    res = client.post(
        "/api/finance/donaldson-thomas-dao/stake",
        json=payload,
    )
    assert res.status_code == 200
    data = res.json()
    assert "DT-STAKE-" in data["stake_id"]
    assert data["vault_id"] == "DONALDSON-THOMAS-CORE-ALPHA"
    assert data["status"] == "STAKED"
