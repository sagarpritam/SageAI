import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_nuclear_pasta_dao_summary():
    response = client.get("/api/finance/nuclear-pasta-dao/summary")
    assert response.status_code == 200
    data = response.json()
    assert data["dao_id"] == "NPYD-PULSAR-CRUST-01"
    assert data["crustal_shear_modulus_erg_cm3"] >= 1.0e30
    assert data["total_staked_compaction_capital_quadrillion_usd"] >= 500.0
    assert data["active_pasta_phases"] >= 4

def test_nuclear_pasta_dao_stake():
    response = client.post(
        "/api/finance/nuclear-pasta-dao/stake",
        json={"phase_id": "NPYD-PHASE-GNOCCHI-01", "stake_volume_quadrillion_usd": 25.0}
    )
    assert response.status_code == 200
    data = response.json()
    assert "NPYD-STAKE-" in data["stake_id"]
    assert data["phase_id"] == "NPYD-PHASE-GNOCCHI-01"
    assert data["status"] == "NUCLEAR_PASTA_STAKED_CONFIRMED"
