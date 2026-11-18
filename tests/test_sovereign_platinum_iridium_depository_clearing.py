from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_sovereign_platinum_iridium_depository_summary():
    response = client.get("/api/finance/sovereign-platinum-iridium-depository/summary")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "GREEN_HYDROGEN_CATALYST_CUSTODY_ACTIVE"
    assert data["total_iridium_troy_oz"] >= 10000.0
    assert data["total_platinum_troy_oz"] >= 50000.0
    assert data["depository_valuation_usd"] >= 2500000000.0
    assert data["supported_green_h2_capacity_gw"] >= 15.0


def test_sovereign_platinum_iridium_depository_vaults():
    response = client.get("/api/finance/sovereign-platinum-iridium-depository/vaults")
    assert response.status_code == 200
    vaults = response.json()
    assert isinstance(vaults, list)
    assert len(vaults) >= 4
    first = vaults[0]
    assert "vault_id" in first
    assert "iridium_oz" in first
    assert "platinum_oz" in first


def test_sovereign_platinum_iridium_depository_settle_catalyst():
    response = client.post(
        "/api/finance/sovereign-platinum-iridium-depository/settle-catalyst",
        json={
            "vault_id": "pgm-vault-zurich-freeport-01",
            "settlement_usd": 72000000.0,
            "iridium_oz": 300.0,
            "platinum_oz": 1200.0,
        },
    )
    assert response.status_code == 200
    receipt = response.json()
    assert receipt["success"] is True
    assert receipt["status"] == "HYDROGEN_CATALYST_FORWARD_SETTLED"
    assert "PGM-CLR-" in receipt["receipt_id"]
    assert receipt["settlement_usd"] == 72000000.0
