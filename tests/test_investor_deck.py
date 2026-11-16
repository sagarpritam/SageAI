"""
Unit Tests for Investor Pitch Deck API and PDF Generation Engine.
"""

import os
from fastapi.testclient import TestClient

from app.main import app
from scripts.generate_investor_deck_pdf import build_investor_deck_pdf

client = TestClient(app)


def test_investor_deck_pdf_generation():
    out = build_investor_deck_pdf()
    assert os.path.isfile(out)
    assert os.path.getsize(out) > 5000
    assert out.endswith("SageAI_Executive_Investor_Deck_v8.7.pdf")


def test_revops_metrics_for_deck():
    # Execute drip campaign to transition leads to PILOT_ACTIVE
    drip_res = client.post("/api/revops/run-drip")
    assert drip_res.status_code == 200

    res = client.get("/api/revops/metrics")
    assert res.status_code == 200
    data = res.json()
    assert "$840,000 ARR" in data["pipeline_contract_value_usd"]
    assert data["active_pilots"] >= 4
