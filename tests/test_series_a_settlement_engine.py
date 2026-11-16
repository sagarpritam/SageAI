"""
Pytest suite for SageAI Series A Closing Wire & Stock Ledger Settlement Engine.
Tests Fedwire clearance, stock certificate tokenization, cap table ledger locking, and FastAPI routes.
"""

import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.services.finance.series_a_settlement_engine import (
    SeriesASettlementEngine,
    series_a_settlement_engine,
)


@pytest.fixture
def client():
    return TestClient(app)


def test_series_a_settlement_engine_service():
    """Verify wire tracking, certificate allocation, and cap table ledger locking."""
    engine = SeriesASettlementEngine()

    status = engine.get_settlement_status()
    assert status["target_raise_usd"] == 6000000.0
    assert status["price_per_share_usd"] == 3.10
    assert status["pre_money_valuation_usd"] == 25000000.0
    assert status["post_money_valuation_usd"] == 31000000.0
    assert status["is_fully_wired"] is True
    assert status["is_ledger_locked"] is False
    assert len(status["investor_allocations"]) == 3

    # Process individual wire
    wire_res = engine.process_wires(investor_id="INV-APEX-01")
    assert wire_res["status"] == "WIRES_PROCESSED_AND_SETTLED"
    assert "INV-APEX-01" in wire_res["updated_investors"]

    # Lock cap table ledger
    lock_res = engine.lock_cap_table_ledger(
        signatory_cfo="Sarah Chen, Chief Financial Officer & RevOps"
    )
    assert lock_res["status"] == "CAP_TABLE_LEDGER_LOCKED_AND_SEALED"
    assert lock_res["total_settled_usd"] == 6000000.0
    assert lock_res["total_shares_tokenized"] == 1935484
    assert lock_res["merkle_root_seal"] is not None

    # Verify locked state
    locked_status = engine.get_settlement_status()
    assert locked_status["is_ledger_locked"] is True
    assert locked_status["merkle_root_seal"] is not None
    assert locked_status["receipt_path"] is not None


def test_series_a_settlement_fastapi(client: TestClient):
    """Verify FastAPI routes for settlement status, process wires, and lock ledger."""
    # GET status
    res = client.get("/api/finance/settlement/status")
    assert res.status_code == 200
    data = res.json()
    assert data["target_raise_usd"] == 6000000.0
    assert data["price_per_share_usd"] == 3.10
    assert len(data["investor_allocations"]) == 3

    # POST process-wires
    wire_res = client.post("/api/finance/settlement/process-wires", json={})
    assert wire_res.status_code == 200
    wire_data = wire_res.json()
    assert wire_data["status"] == "WIRES_PROCESSED_AND_SETTLED"
    assert wire_data["total_cleared_usd"] == 6000000.0

    # POST lock-ledger
    lock_res = client.post(
        "/api/finance/settlement/lock-ledger",
        json={"signatory_cfo": "Sarah Chen, Chief Financial Officer & RevOps"},
    )
    assert lock_res.status_code == 200
    lock_data = lock_res.json()
    assert lock_data["status"] == "CAP_TABLE_LEDGER_LOCKED_AND_SEALED"
    assert lock_data["total_settled_usd"] == 6000000.0
    assert lock_data["total_shares_tokenized"] == 1935484
    assert lock_data["merkle_root_seal"] is not None
