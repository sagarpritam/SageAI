from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_chiral_anomaly_summary_and_vaults():
    res = client.get("/api/finance/chiral-anomaly-dao/summary")
    assert res.status_code == 200
    data = res.json()
    assert data["dao_id"] == "CHIRAL-ANOMALY-DAO-01"
    assert data["total_staked_axial_capital_quadrillion_usd"] >= 1000.0
    assert data["projected_annualized_yield_percent"] >= 37.0

    res_v = client.get("/api/finance/chiral-anomaly-dao/vaults")
    assert res_v.status_code == 200
    vaults = res_v.json()
    assert len(vaults) >= 4

def test_chiral_anomaly_stake():
    res = client.post("/api/finance/chiral-anomaly-dao/stake", json={
        "vault_id": "ABJ-TRIANGLE-ANOMALY-CORE",
        "stake_volume_quadrillion_usd": 55.0
    })
    assert res.status_code == 200
    data = res.json()
    assert "CHIRAL-STAKE-" in data["stake_id"]
    assert data["status"] == "AXIAL_ANOMALY_CURRENT_STAKED"
