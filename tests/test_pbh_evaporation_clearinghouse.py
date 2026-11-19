import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_pbh_evaporation_summary():
    response = client.get("/api/finance/pbh-evaporation-clearinghouse/summary")
    assert response.status_code == 200
    data = response.json()
    assert data["exchange_id"] == "PBHE-HAWKING-DECAY-01"
    assert data["hawking_temperature_kelvin"] >= 1.0e11
    assert data["total_securitized_evaporation_capital_quadrillion_usd"] >= 500.0
    assert data["active_evaporation_tranches"] >= 4

def test_pbh_evaporation_hedge():
    response = client.post(
        "/api/finance/pbh-evaporation-clearinghouse/hedge",
        json={"tranche_id": "PBHE-TRANCHE-ULTRAFAST-BURST", "hedge_amount_quadrillion_usd": 20.0}
    )
    assert response.status_code == 200
    data = response.json()
    assert "PBHE-HEDGE-" in data["hedge_id"]
    assert data["tranche_id"] == "PBHE-TRANCHE-ULTRAFAST-BURST"
    assert data["status"] == "HAWKING_EVAPORATION_HEDGE_SETTLED"
