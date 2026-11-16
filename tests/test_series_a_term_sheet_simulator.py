"""
Pytest suite for SageAI Series A Institutional Term Sheet Simulator & Syndicate Closing Engine.
Tests NVCA term sheet modeling, syndicate allocation verification, counter-signature execution, and FastAPI routes.
"""

import os
import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.services.finance.series_a_term_sheet_simulator import (
    SeriesATermSheetSimulator,
    series_a_term_sheet_simulator,
    TERM_SHEET_JSON_OUTPUT,
)


@pytest.fixture
def client():
    return TestClient(app)


def test_series_a_term_sheet_service():
    """Verify term sheet economics, syndicate allocations, and counter-signature execution."""
    service = SeriesATermSheetSimulator()
    model = service.get_term_sheet_model()
    assert model["target_raise_usd"] == 6000000
    assert model["total_committed_usd"] == 6000000
    assert model["subscription_rate_pct"] == 100.0
    assert model["is_fully_subscribed"] is True
    assert model["term_sheet"]["investor_ownership_pct"] == 19.35
    assert len(model["term_sheet"]["syndicate_allocations"]) == 3

    # Execute counter-signature
    exec_res = service.execute_term_sheet()
    assert exec_res["closing_status"] == "TERM_SHEET_EXECUTED"
    assert exec_res["execution_certificate"] == "CERT-SERIES-A-CLOSE-2026"
    assert os.path.exists(TERM_SHEET_JSON_OUTPUT)
    assert exec_res["merkle_record_hash"] is not None


def test_series_a_term_sheet_fastapi_endpoints(client):
    """Test FastAPI term sheet simulator endpoints."""
    # GET /api/finance/term-sheet/model
    res = client.get("/api/finance/term-sheet/model")
    assert res.status_code == 200
    data = res.json()
    assert data["target_raise_usd"] == 6000000
    assert data["term_sheet"]["company_name"] == "SageAI Security Inc."
    assert data["term_sheet"]["pre_money_valuation_usd"] == 25000000

    # POST /api/finance/term-sheet/execute
    exec_res = client.post("/api/finance/term-sheet/execute")
    assert exec_res.status_code == 200
    exec_data = exec_res.json()
    assert exec_data["closing_status"] == "TERM_SHEET_EXECUTED"
    assert exec_data["contract_receipt_path"] is not None
