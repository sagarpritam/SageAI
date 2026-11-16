"""
Pytest suite for SageAI Series A Financial & Due Diligence Data Room.
Tests SaaS unit economics, Cap Table, PDF memorandum compilation, and FastAPI routes.
"""

import os
import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.services.finance.series_a_data_room import (
    series_a_data_room,
    SeriesADataRoom,
    SERIES_A_PDF_OUTPUT,
    SERIES_A_JSON_OUTPUT,
)


@pytest.fixture
def client():
    return TestClient(app)


def test_series_a_data_room_service():
    """Verify Series A financial model and PDF compilation."""
    service = SeriesADataRoom()
    model = service.get_financial_model()
    assert model["unit_economics"]["current_recognized_arr_usd"] == 840000
    assert model["unit_economics"]["projected_year1_arr_usd"] == 3400000
    assert model["unit_economics"]["net_revenue_retention_pct"] == 142.0
    assert model["unit_economics"]["rule_of_40_score"] == 82.0
    assert len(model["enterprise_cohorts"]) == 4

    # Compile data room artifacts
    manifest = service.compile_data_room()
    assert os.path.exists(SERIES_A_PDF_OUTPUT)
    assert os.path.exists(SERIES_A_JSON_OUTPUT)
    assert manifest["pdf_size_bytes"] > 1000
    assert manifest["merkle_record_hash"] is not None


def test_series_a_fastapi_endpoints(client):
    """Test FastAPI Series A endpoints."""
    # GET /api/finance/series-a/model
    res = client.get("/api/finance/series-a/model")
    assert res.status_code == 200
    data = res.json()
    assert data["round_metadata"]["pre_money_valuation_usd"] == 25000000
    assert data["unit_economics"]["cac_payback_months"] <= 2.0

    # POST /api/finance/series-a/recompile
    rec_res = client.post("/api/finance/series-a/recompile")
    assert rec_res.status_code == 200
    rec_data = rec_res.json()
    assert rec_data["status"] == "RECOMPILED"
    assert rec_data["manifest"]["pdf_size_bytes"] > 1000

    # GET /api/finance/series-a/pdf
    pdf_res = client.get("/api/finance/series-a/pdf")
    assert pdf_res.status_code == 200
    assert pdf_res.headers["content-type"] == "application/pdf"
    assert len(pdf_res.content) > 1000
