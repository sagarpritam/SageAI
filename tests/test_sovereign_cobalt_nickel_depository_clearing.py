from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_sovereign_cobalt_nickel_depository_summary():
    response = client.get("/api/finance/sovereign-cobalt-nickel-depository/summary")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "SEABED_NODULE_CRITICAL_MINERALS_ACTIVE"
    assert data["total_stock_cobalt_nickel_tons"] >= 30000.0
    assert data["depository_valuation_usd"] >= 2000000000.0
    assert data["cobalt_metric_tons"] >= 5000.0
    assert data["nickel_class1_metric_tons"] >= 20000.0


def test_sovereign_cobalt_nickel_depository_vaults():
    response = client.get("/api/finance/sovereign-cobalt-nickel-depository/vaults")
    assert response.status_code == 200
    vaults = response.json()
    assert isinstance(vaults, list)
    assert len(vaults) >= 4
    first = vaults[0]
    assert "vault_id" in first
    assert "cobalt_tons" in first
    assert "nickel_tons" in first


def test_sovereign_cobalt_nickel_depository_settle_hedging():
    response = client.post(
        "/api/finance/sovereign-cobalt-nickel-depository/settle-hedging",
        json={
            "vault_id": "nodule-vault-manzanillo-01",
            "settlement_usd": 65000000.0,
            "cobalt_tons": 75.0,
            "nickel_tons": 325.0,
        },
    )
    assert response.status_code == 200
    receipt = response.json()
    assert receipt["success"] is True
    assert receipt["status"] == "BATTERY_MINERALS_HEDGING_SETTLED"
    assert "NODULE-SETTLE-" in receipt["receipt_id"]
    assert receipt["settlement_usd"] == 65000000.0
