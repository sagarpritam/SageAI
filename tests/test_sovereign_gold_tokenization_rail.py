from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_sovereign_gold_summary():
    response = client.get("/api/finance/sovereign-gold-tokenization/summary")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "LBMA_ALLOCATED_BULLION_ACTIVE"
    assert data["total_allocated_gold_metric_tons"] >= 1000.0
    assert data["gold_backing_notional_usd"] >= 1e11
    assert data["instant_dvp_settlement_sla_sec"] <= 2.0


def test_sovereign_gold_vaults():
    response = client.get("/api/finance/sovereign-gold-tokenization/vaults")
    assert response.status_code == 200
    vaults = response.json()
    assert isinstance(vaults, list)
    assert len(vaults) >= 4
    first = vaults[0]
    assert "vault_id" in first
    assert "allocated_tons" in first


def test_sovereign_gold_settle_dvp():
    response = client.post(
        "/api/finance/sovereign-gold-tokenization/settle-dvp",
        json={"vault_id": "vault-bank-of-england-01", "settlement_usd": 125000000.0},
    )
    assert response.status_code == 200
    receipt = response.json()
    assert receipt["success"] is True
    assert receipt["status"] == "SOVEREIGN_GOLD_DVP_SETTLED"
    assert receipt["settlement_usd"] == 125000000.0
    assert "GOLD-DVP-" in receipt["receipt_id"]
