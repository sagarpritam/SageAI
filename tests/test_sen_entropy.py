import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_sen_entropy_summary_and_vaults():
    res = client.get("/api/finance/sen-entropy-dao/summary")
    assert res.status_code == 200
    data = res.json()
    assert data["dao_id"] == "SEN-ENTROPY-DAO-01"
    assert data["total_staked_entropy_capital_quadrillion_usd"] >= 1350.0
    assert data["projected_annualized_yield_percent"] >= 52.0
    assert data["active_entropy_vaults"] >= 4

    vt_res = client.get("/api/finance/sen-entropy-dao/vaults")
    assert vt_res.status_code == 200
    vaults = vt_res.json()
    assert len(vaults) >= 4
    assert any(v["vault_id"] == "SEN-ENTROPY-FUNCTION-CORE" for v in vaults)


def test_sen_entropy_stake():
    payload = {
        "vault_id": "SEN-ENTROPY-FUNCTION-CORE",
        "stake_volume_quadrillion_usd": 60.0,
    }
    res = client.post("/api/finance/sen-entropy-dao/stake", json=payload)
    assert res.status_code == 200
    data = res.json()
    assert "SEN-STAKE-" in data["stake_id"]
    assert data["vault_id"] == "SEN-ENTROPY-FUNCTION-CORE"
    assert data["staked_volume_quadrillion_usd"] == 60.0
    assert data["status"] == "STAKED"
