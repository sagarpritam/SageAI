from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_hawking_area_dao_summary_and_vaults():
    res = client.get("/api/finance/hawking-area-dao/summary")
    assert res.status_code == 200
    data = res.json()
    assert data["dao_id"] == "HAWKING-AREA-DAO-01"
    assert data["total_staked_horizon_capital_quadrillion_usd"] >= 900.0
    assert data["projected_annualized_yield_percent"] >= 34.0

    res_v = client.get("/api/finance/hawking-area-dao/vaults")
    assert res_v.status_code == 200
    vaults = res_v.json()
    assert len(vaults) >= 4

def test_hawking_area_dao_stake():
    res = client.post("/api/finance/hawking-area-dao/stake", json={
        "vault_id": "IRREVERSIBLE-HORIZON-GROWTH",
        "stake_volume_quadrillion_usd": 45.0
    })
    assert res.status_code == 200
    data = res.json()
    assert "HAWKING-STAKE-" in data["stake_id"]
    assert data["status"] == "HORIZON_ENTROPY_CAPITAL_STAKED"
