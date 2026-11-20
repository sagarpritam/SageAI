import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_ryu_takayanagi_dao_summary():
    response = client.get("/api/finance/ryu-takayanagi-dao/summary")
    assert response.status_code == 200
    data = response.json()
    assert data["dao_id"] == "RYU-TAKAYANAGI-DAO-01"
    assert data["total_staked_extremal_capital_quadrillion_usd"] >= 1200.0
    assert data["projected_annualized_yield_percent"] >= 46.0
    assert data["status"] == "RYU_TAKAYANAGI_DAO_ACTIVE"
    assert data["active_extremal_vaults"] >= 4

def test_ryu_takayanagi_dao_stake():
    response = client.post("/api/finance/ryu-takayanagi-dao/stake", json={
        "vault_id": "RYU-TAKAYANAGI-MINIMAL-SURFACE-CORE",
        "stake_volume_quadrillion_usd": 75.0
    })
    assert response.status_code == 200
    data = response.json()
    assert "RYU-STAKE-" in data["stake_id"]
    assert data["vault_id"] == "RYU-TAKAYANAGI-MINIMAL-SURFACE-CORE"
    assert data["staked_volume_quadrillion_usd"] == 75.0
    assert data["status"] == "EXTREMAL_SURFACE_CAPITAL_STAKED"
