"""
Pytest suite for SageAI Enterprise Board of Directors Security Dossier.
Validates PDF compilation, JSON metadata integrity, and FastAPI endpoint contracts.
"""

import os
import pytest
from fastapi.testclient import TestClient

from app.main import app
from scripts.generate_board_security_dossier import (
    PDF_OUTPUT,
    JSON_OUTPUT,
    build_board_dossier,
)


@pytest.fixture
def client():
    return TestClient(app)


def test_build_board_dossier_script():
    """Verify that build_board_dossier produces valid PDF and JSON artifacts."""
    dossier = build_board_dossier()
    assert os.path.exists(PDF_OUTPUT)
    assert os.path.getsize(PDF_OUTPUT) > 5000

    assert os.path.exists(JSON_OUTPUT)
    assert dossier["dossier_id"] == "DOSSIER-BOARD-2026-Q4-v8.7"
    assert dossier["executive_kpis"]["total_recognized_arr_usd"] == 840000
    assert dossier["executive_kpis"]["enterprise_pilot_count"] == 4
    assert dossier["executive_kpis"]["waf_clamp_sla_passed"] is True
    assert dossier["executive_kpis"]["overall_containment_ratio"] == 1.0
    assert len(dossier["enterprise_accounts"]) == 4
    assert "SOC 2 Type II" in dossier["compliance_certifications"]


def test_board_dossier_fastapi_endpoints(client):
    """Test FastAPI board dossier router endpoints."""
    # GET /api/board/dossier
    res = client.get("/api/board/dossier")
    assert res.status_code == 200
    data = res.json()
    assert data["dossier_id"] == "DOSSIER-BOARD-2026-Q4-v8.7"
    assert data["executive_kpis"]["total_recognized_arr_usd"] == 840000
    assert data["executive_kpis"]["mean_waf_clamp_latency_ms"] <= 0.20

    # POST /api/board/dossier/generate
    res_gen = client.post("/api/board/dossier/generate")
    assert res_gen.status_code == 200
    gen_data = res_gen.json()
    assert gen_data["executive_kpis"]["conversion_rate_pct"] == 100.0

    # GET /api/board/dossier/pdf
    res_pdf = client.get("/api/board/dossier/pdf")
    assert res_pdf.status_code == 200
    assert res_pdf.headers["content-type"] == "application/pdf"
    assert len(res_pdf.content) > 5000
