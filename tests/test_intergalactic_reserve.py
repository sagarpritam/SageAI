import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.services.finance.intergalactic_reserve_clearinghouse import IntergalacticReserveService

client = TestClient(app)


def test_intergalactic_reserve_service():
    service = IntergalacticReserveService()
    summary = service.get_summary()
    assert summary["reserve_clearinghouse_id"] == "ir-clearinghouse-basel6-01"
    assert summary["total_underwritten_liquidity_usd"] >= 200000000000.0
    assert summary["multi_stellar_collateral_ratio_pct"] >= 150.0

    pools = service.list_pools()
    assert len(pools) >= 4

    receipt = service.clear_intergalactic_settlement(
        pool_id="pool-sol-alpha-centauri-01",
        settlement_usd=5000000000.0,
    )
    assert receipt["success"] is True
    assert receipt["status"] == "INTERGALACTIC_SETTLEMENT_CLEARED"
    assert receipt["settlement_usd"] == 5000000000.0


def test_intergalactic_reserve_api_endpoints():
    res_sum = client.get("/api/finance/intergalactic-reserve/summary")
    assert res_sum.status_code == 200
    assert res_sum.json()["reserve_clearinghouse_id"] == "ir-clearinghouse-basel6-01"

    res_pls = client.get("/api/finance/intergalactic-reserve/pools")
    assert res_pls.status_code == 200
    assert len(res_pls.json()) >= 4

    res_clr = client.post(
        "/api/finance/intergalactic-reserve/clear-settlement",
        json={"pool_id": "pool-sol-alpha-centauri-01", "settlement_usd": 5000000000.0},
    )
    assert res_clr.status_code == 200
    data_clr = res_clr.json()
    assert data_clr["success"] is True
    assert data_clr["status"] == "INTERGALACTIC_SETTLEMENT_CLEARED"
