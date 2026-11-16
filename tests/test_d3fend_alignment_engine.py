"""
Pytest suite for SageAI Automated Continuous Threat Modeling & MITRE D3FEND Alignment.
Tests posture score calculation, D3FEND category coverage, dynamic defense evaluation, and FastAPI routes.
"""

import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.services.threat_modeling.d3fend_alignment_engine import (
    d3fend_alignment_engine,
    D3fendAlignmentEngine,
)


@pytest.fixture
def client():
    return TestClient(app)


def test_d3fend_alignment_service():
    """Verify D3FEND defensive posture score and dynamic defense mapping."""
    service = D3fendAlignmentEngine()
    overview = service.get_posture_overview()
    assert overview["overall_posture_score"] >= 95.0
    assert "Model" in overview["categories"]
    assert "Harden" in overview["categories"]
    assert "Detect" in overview["categories"]
    assert "Isolate" in overview["categories"]
    assert "Deceive" in overview["categories"]
    assert "Evict" in overview["categories"]
    assert len(overview["mappings"]) >= 4

    # Evaluate new mitigation
    eval_res = service.evaluate_new_mitigation(
        attack_technique="T1078",
        mitigation_name="FIPS 204 ML-DSA Zero-Leakage Credential Boundary",
        defensive_category="Harden",
        d3fend_id="D3-EIA",
    )
    assert eval_res["status"] == "MAPPED_AND_EVALUATED"
    assert eval_res["mapping"]["mitre_attack_id"] == "T1078"
    assert eval_res["merkle_record_hash"] is not None


def test_d3fend_fastapi_endpoints(client):
    """Test FastAPI D3FEND posture and evaluation endpoints."""
    # GET /api/threat-modeling/d3fend/posture
    res = client.get("/api/threat-modeling/d3fend/posture")
    assert res.status_code == 200
    data = res.json()
    assert data["overall_posture_score"] >= 95.0
    assert data["status"] == "CONTINUOUS_EVALUATION_ACTIVE"

    # POST /api/threat-modeling/d3fend/evaluate
    eval_payload = {
        "attack_technique": "T1566",
        "mitigation_name": "Canary Email Honeytoken Link Disarm",
        "defensive_category": "Deceive",
        "d3fend_id": "D3-DEC",
    }
    eval_res = client.post("/api/threat-modeling/d3fend/evaluate", json=eval_payload)
    assert eval_res.status_code == 200
    eval_data = eval_res.json()
    assert eval_data["status"] == "MAPPED"
    assert eval_data["evaluation"]["mapping"]["d3fend_technique_id"] == "D3-DEC"
