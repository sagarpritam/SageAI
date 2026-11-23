import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_wrt_tqft_summary_and_vaults():
    res = client.get("/api/finance/wrt-tqft-quantum-dao/summary")
    assert res.status_code == 200
    data = res.json()
    assert data["dao_id"] == "WRT-TQFT-DAO-01"
    assert data["total_staked_wrt_capital_quadrillion_usd"] >= 2100.0
    assert data["projected_annualized_yield_percent"] >= 74.0
    assert data["active_wrt_vaults"] >= 4

    vt_res = client.get("/api/finance/wrt-tqft-quantum-dao/vaults")
    assert vt_res.status_code == 200
    vaults = vt_res.json()
    assert len(vaults) >= 4
    assert any(v["vault_id"] == "WRT-CHERN-SIMONS-CORE" for v in vaults)


def test_wrt_tqft_stake():
    payload = {
        "vault_id": "WRT-CHERN-SIMONS-CORE",
        "stake_amount_quadrillion_usd": 50.0,
    }
    res = client.post("/api/finance/wrt-tqft-quantum-dao/stake", json=payload)
    assert res.status_code == 200
    data = res.json()
    assert "WRT-STAKE-" in data["stake_id"]
    assert data["vault_id"] == "WRT-CHERN-SIMONS-CORE"
    assert data["staked_volume_quadrillion_usd"] == 50.0
    assert data["status"] == "CAPITAL_STAKED"
