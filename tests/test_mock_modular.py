import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_mock_modular_summary_and_vaults():
    res = client.get("/api/finance/mock-modular-dao/summary")
    assert res.status_code == 200
    data = res.json()
    assert data["dao_id"] == "MOCK-MODULAR-DAO-01"
    assert data["total_staked_mock_modular_capital_quadrillion_usd"] >= 1400.0
    assert data["projected_annualized_yield_percent"] >= 54.0
    assert data["active_mock_modular_vaults"] >= 4

    vt_res = client.get("/api/finance/mock-modular-dao/vaults")
    assert vt_res.status_code == 200
    vaults = vt_res.json()
    assert len(vaults) >= 4
    assert any(v["vault_id"] == "DGM-MOCK-MODULAR-CORE" for v in vaults)


def test_mock_modular_stake():
    payload = {
        "vault_id": "DGM-MOCK-MODULAR-CORE",
        "stake_volume_quadrillion_usd": 65.0,
    }
    res = client.post("/api/finance/mock-modular-dao/stake", json=payload)
    assert res.status_code == 200
    data = res.json()
    assert "MOCK-STAKE-" in data["stake_id"]
    assert data["vault_id"] == "DGM-MOCK-MODULAR-CORE"
    assert data["staked_volume_quadrillion_usd"] == 65.0
    assert data["status"] == "STAKED"
