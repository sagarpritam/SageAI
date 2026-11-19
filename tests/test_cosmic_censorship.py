from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_cosmic_censorship_summary_and_vaults():
    res = client.get("/api/finance/cosmic-censorship-dao/summary")
    assert res.status_code == 200
    data = res.json()
    assert data["dao_id"] == "COSMIC-CENSORSHIP-DAO-01"
    assert data["total_staked_censorship_capital_quadrillion_usd"] >= 950.0
    assert data["projected_annualized_yield_percent"] >= 35.0

    res_v = client.get("/api/finance/cosmic-censorship-dao/vaults")
    assert res_v.status_code == 200
    vaults = res_v.json()
    assert len(vaults) >= 4

def test_cosmic_censorship_stake():
    res = client.post("/api/finance/cosmic-censorship-dao/stake", json={
        "vault_id": "KERR-NEWMAN-EXTREMALITY-SHIELD",
        "stake_volume_quadrillion_usd": 50.0
    })
    assert res.status_code == 200
    data = res.json()
    assert "CENSOR-STAKE-" in data["stake_id"]
    assert data["status"] == "CENSORSHIP_ENCLOSURE_CAPITAL_STAKED"
