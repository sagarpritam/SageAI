import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.services.finance.dark_matter_halo_dao import DarkMatterHaloDAOService

client = TestClient(app)


def test_dark_matter_halo_dao_service():
    service = DarkMatterHaloDAOService()
    summary = service.get_dao_summary()
    assert summary["dao_id"] == "DMH-SECURITIZATION-DAO-01"
    assert summary["total_securitized_capital_quadrillion_usd"] >= 200.0
    assert summary["gravitational_repo_yield_apy"] >= 10.0

    tranches = service.get_halo_tranches()
    assert len(tranches) >= 4

    receipt = service.auction_halo_notes(
        tranche_id="DMH-CORE-NFW-01",
        capital_quadrillion_usd=5.0,
    )
    assert receipt["auction_id"].startswith("AUC-DMH-")
    assert receipt["status"] == "AUCTION_SETTLED_MINTED"
    assert receipt["allocated_capital_quadrillion_usd"] == 5.0


def test_dark_matter_halo_dao_api_endpoints():
    res_sum = client.get("/api/finance/dark-matter-halo-dao/summary")
    assert res_sum.status_code == 200
    assert res_sum.json()["dao_id"] == "DMH-SECURITIZATION-DAO-01"

    res_tr = client.get("/api/finance/dark-matter-halo-dao/tranches")
    assert res_tr.status_code == 200
    assert len(res_tr.json()) >= 4

    res_auc = client.post(
        "/api/finance/dark-matter-halo-dao/auction",
        json={
            "tranche_id": "DMH-CORE-NFW-01",
            "capital_quadrillion_usd": 4.0,
        },
    )
    assert res_auc.status_code == 200
    data = res_auc.json()
    assert data["auction_id"].startswith("AUC-DMH-")
    assert data["status"] == "AUCTION_SETTLED_MINTED"
