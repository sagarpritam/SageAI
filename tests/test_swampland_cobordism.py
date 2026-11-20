import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_swampland_cobordism_summary():
    response = client.get("/api/finance/swampland-cobordism-dao/summary")
    assert response.status_code == 200
    data = response.json()
    assert data["dao_id"] == "SWAMPLAND-COBORDISM-DAO-01"
    assert data["total_staked_cobordism_capital_quadrillion_usd"] >= 1250.0
    assert data["projected_annualized_yield_percent"] >= 48.0
    assert data["status"] == "SWAMPLAND_COBORDISM_DAO_ACTIVE"
    assert data["active_cobordism_vaults"] >= 4

def test_swampland_cobordism_stake():
    response = client.post("/api/finance/swampland-cobordism-dao/stake", json={
        "vault_id": "COBORDISM-VANISHING-CLASS-CORE",
        "stake_volume_quadrillion_usd": 80.0
    })
    assert response.status_code == 200
    data = response.json()
    assert "COBORDISM-STAKE-" in data["stake_id"]
    assert data["vault_id"] == "COBORDISM-VANISHING-CLASS-CORE"
    assert data["staked_volume_quadrillion_usd"] == 80.0
    assert data["status"] == "COBORDISM_CAPITAL_STAKED"
