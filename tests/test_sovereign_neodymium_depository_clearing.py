from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_sovereign_neodymium_depository_summary():
    response = client.get("/api/finance/sovereign-neodymium-depository/summary")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "RARE_EARTH_PERMANENT_MAGNET_CUSTODY_ACTIVE"
    assert data["total_stock_ndfeb_metric_tons"] >= 8000.0
    assert data["depository_valuation_usd"] >= 3000000000.0
    assert data["remanence_br_tesla"] >= 1.4
    assert data["coercivity_hcj_ka_per_m"] >= 2000.0


def test_sovereign_neodymium_depository_vaults():
    response = client.get("/api/finance/sovereign-neodymium-depository/vaults")
    assert response.status_code == 200
    vaults = response.json()
    assert isinstance(vaults, list)
    assert len(vaults) >= 4
    first = vaults[0]
    assert "vault_id" in first
    assert "stock_metric_tons" in first
    assert "grade" in first


def test_sovereign_neodymium_depository_settle_offtake():
    response = client.post(
        "/api/finance/sovereign-neodymium-depository/settle-offtake",
        json={
            "vault_id": "ndfeb-depot-rotterdam-01",
            "settlement_usd": 85000000.0,
            "ndfeb_metric_tons": 212.5,
        },
    )
    assert response.status_code == 200
    receipt = response.json()
    assert receipt["success"] is True
    assert receipt["status"] == "PERMANENT_MAGNET_OFFTAKE_SETTLED"
    assert "NDFEB-SETTLE-" in receipt["receipt_id"]
    assert receipt["settlement_usd"] == 85000000.0
