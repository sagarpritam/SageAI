from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_sovereign_helium3_depository_summary():
    response = client.get("/api/finance/sovereign-helium3-depository/summary")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "LUNAR_REGOLITH_HE3_CUSTODY_ACTIVE"
    assert data["total_allocated_he3_kg"] >= 2000.0
    assert data["fusion_energy_equivalent_petajoules"] >= 1500.0
    assert data["isotopic_purity_pct"] >= 99.99
    assert data["depository_valuation_usd"] >= 10000000000.0


def test_sovereign_helium3_depository_vaults():
    response = client.get("/api/finance/sovereign-helium3-depository/vaults")
    assert response.status_code == 200
    vaults = response.json()
    assert isinstance(vaults, list)
    assert len(vaults) >= 4
    first = vaults[0]
    assert "vault_id" in first
    assert "allocated_kg" in first
    assert "cryo_temp_k" in first


def test_sovereign_helium3_depository_settle_forward():
    response = client.post(
        "/api/finance/sovereign-helium3-depository/settle-forward",
        json={
            "vault_id": "he3-vault-shackleton-01",
            "settlement_usd": 100000000.0,
            "he3_kg_allocated": 10.0,
        },
    )
    assert response.status_code == 200
    receipt = response.json()
    assert receipt["success"] is True
    assert receipt["status"] == "HELIUM3_FUSION_FORWARD_SETTLED"
    assert "HE3-CLR-" in receipt["receipt_id"]
    assert receipt["settlement_usd"] == 100000000.0
