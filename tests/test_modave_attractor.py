import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_modave_attractor_summary():
    response = client.get("/api/finance/modave-attractor-dao/summary")
    assert response.status_code == 200
    data = response.json()
    assert data["dao_id"] == "MODAVE-ATTRACTOR-DAO-01"
    assert data["total_staked_attractor_capital_quadrillion_usd"] >= 1300.0
    assert data["projected_annualized_yield_percent"] >= 50.0
    assert data["status"] == "MODAVE_ATTRACTOR_DAO_ACTIVE"
    assert data["active_attractor_vaults"] >= 4

def test_modave_attractor_stake():
    response = client.post("/api/finance/modave-attractor-dao/stake", json={
        "vault_id": "FKS-CENTRAL-CHARGE-CORE",
        "stake_volume_quadrillion_usd": 85.0
    })
    assert response.status_code == 200
    data = response.json()
    assert "MODAVE-STAKE-" in data["stake_id"]
    assert data["vault_id"] == "FKS-CENTRAL-CHARGE-CORE"
    assert data["staked_volume_quadrillion_usd"] == 85.0
    assert data["status"] == "ATTRACTOR_CAPITAL_STAKED"
