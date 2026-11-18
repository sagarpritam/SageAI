from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_sovereign_lithium_summary():
    response = client.get("/api/finance/sovereign-lithium-reserve/summary")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "BATTERY_GRADE_LIOH_ACTIVE"
    assert data["total_physical_reserve_metric_tons"] >= 150000.0
    assert data["reserve_market_value_usd"] >= 1e10
    assert data["participating_gigafactories"] >= 10


def test_sovereign_lithium_facilities():
    response = client.get("/api/finance/sovereign-lithium-reserve/facilities")
    assert response.status_code == 200
    facilities = response.json()
    assert isinstance(facilities, list)
    assert len(facilities) >= 4
    first = facilities[0]
    assert "facility_id" in first
    assert "physical_stock_tons" in first


def test_sovereign_lithium_execute_swap():
    response = client.post(
        "/api/finance/sovereign-lithium-reserve/execute-swap",
        json={"facility_id": "lithium-depot-nevada-01", "swap_amount_usd": 150000000.0},
    )
    assert response.status_code == 200
    receipt = response.json()
    assert receipt["success"] is True
    assert receipt["status"] == "LITHIUM_RESERVE_SWAP_EXECUTED"
    assert receipt["swap_amount_usd"] == 150000000.0
    assert "LI-SWAP-" in receipt["receipt_id"]
