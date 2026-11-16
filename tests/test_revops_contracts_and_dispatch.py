"""
Pytest Suite for Enterprise RevOps Outreach, SLA Contract Execution & Batch Dispatch.
"""

import os
import json
import pytest
from pathlib import Path
from fastapi.testclient import TestClient

from app.main import app
from app.services.outreach_service import get_outreach_service

client = TestClient(app)
ROOT_DIR = Path(__file__).resolve().parent.parent


def test_generate_enterprise_sla_contract():
    """Verify SLA contract generation with performance clauses and HMAC signatures."""
    svc = get_outreach_service()
    contract = svc.generate_enterprise_sla_contract("LEAD-APEX-01")

    assert contract["lead_id"] == "LEAD-APEX-01"
    assert contract["company_name"] == "Apex Global Securities"
    assert contract["arr_contract_value_usd"] == 240000
    assert "contract_id" in contract
    assert contract["contract_id"].startswith("SLA-LEAD-APEX-01-")
    assert len(contract["cryptographic_signature"]) == 64

    # Validate SLA Terms
    sla_terms = contract["sla_terms"]
    assert "99.999%" in sla_terms["uptime_availability"]
    assert "Sub-0.20ms" in sla_terms["waf_clamp_latency"]
    assert "Sub-60s" in sla_terms["ast_autofix_sla"]
    assert "FIPS 203" in sla_terms["quantum_safe_boundary"]
    assert "$10,000,000" in sla_terms["indemnity_coverage_usd"]


def test_sign_enterprise_sla_contract():
    """Verify digital signature execution and certificate issuance."""
    svc = get_outreach_service()
    sign_res = svc.sign_enterprise_sla_contract("LEAD-NEXUS-02", signed_by="Dr. Sarah Lin")

    assert sign_res["status"] == "CONTRACT_EXECUTED"
    assert sign_res["execution_certificate"].startswith("CERT-EXEC-")
    assert sign_res["recognized_arr_usd"] == 180000
    assert sign_res["signed_by"] == "Dr. Sarah Lin"

    # Lead status must now be CONTRACT_EXECUTED
    lead = svc.get_lead("LEAD-NEXUS-02")
    assert lead["status"] == "CONTRACT_EXECUTED"
    assert lead["execution_certificate"] == sign_res["execution_certificate"]


def test_batch_dispatch_sequence():
    """Verify multi-channel batch outreach dispatch across all enterprise accounts."""
    svc = get_outreach_service()
    batch_res = svc.dispatch_batch_sequence(sequence_touch=1, channel="SMTP_TLS")

    assert batch_res["batch_dispatch_status"] == "SUCCESSFULLY_TRANSMITTED"
    assert batch_res["total_dispatches"] == 4
    assert len(batch_res["records"]) == 4

    companies = [r["company_name"] for r in batch_res["records"]]
    assert "Apex Global Securities" in companies
    assert "Vanguard Aerospace & Defense Systems" in companies


def test_revops_contract_and_dispatch_api_endpoints():
    """Test FastAPI endpoints for contract retrieval, digital signature, and batch dispatch."""
    # GET contract
    res_get = client.get("/api/revops/contract/LEAD-CLOUD-03")
    assert res_get.status_code == 200
    contract = res_get.json()
    assert contract["lead_id"] == "LEAD-CLOUD-03"
    assert contract["arr_contract_value_usd"] == 200000

    # POST sign contract
    res_sign = client.post(
        "/api/revops/contract/LEAD-CLOUD-03/sign",
        json={"signed_by": "Alex Chen"},
    )
    assert res_sign.status_code == 200
    sign_data = res_sign.json()
    assert sign_data["status"] == "CONTRACT_EXECUTED"
    assert sign_data["execution_certificate"].startswith("CERT-EXEC-")

    # POST batch dispatch
    res_batch = client.post(
        "/api/revops/dispatch-batch",
        json={"sequence_touch": 2, "channel": "MULTI_CHANNEL_OMNI"},
    )
    assert res_batch.status_code == 200
    batch_data = res_batch.json()
    assert batch_data["total_dispatches"] == 4


def test_contracts_artifacts_exist():
    """Verify generated SLA contracts artifacts directory and master index."""
    contracts_dir = ROOT_DIR / "artifacts" / "contracts"
    assert contracts_dir.exists(), "artifacts/contracts/ directory must exist"

    master_index_path = contracts_dir / "Enterprise_SLA_Contracts_Index.json"
    assert master_index_path.exists(), "Enterprise_SLA_Contracts_Index.json must exist"

    with open(master_index_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    assert data["total_contracts_executed"] == 4
    assert data["total_pipeline_arr_usd"] == "$840,000 ARR"
    assert data["conversion_rate_pct"] == 100.0
