"""
Pytest suite for SageAI Enterprise SOC 2 Type II Continuous Evidence Packager.
Tests evidence collection, ZIP bundle integrity, manifest creation, and FastAPI routes.
"""

import os
import zipfile
import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.services.compliance.soc2_evidence_packager import (
    soc2_evidence_packager,
    SOC2_ZIP_OUTPUT,
    SOC2_MANIFEST_OUTPUT,
)


@pytest.fixture
def client():
    return TestClient(app)


def test_soc2_evidence_packaging_service():
    """Verify SOC 2 evidence packager produces valid ZIP and manifest."""
    manifest = soc2_evidence_packager.build_evidence_package()
    assert os.path.exists(SOC2_ZIP_OUTPUT)
    assert os.path.exists(SOC2_MANIFEST_OUTPUT)

    assert manifest["readiness_score_pct"] == 100.0
    assert manifest["bundle_size_bytes"] > 0
    assert manifest["bundle_sha256"] is not None
    assert manifest["merkle_record_hash"] is not None
    assert manifest["enterprise_evidence"]["total_reconciled_arr_usd"] >= 840000

    # Inspect contents of the generated ZIP bundle
    with zipfile.ZipFile(SOC2_ZIP_OUTPUT, "r") as zf:
        namelist = zf.namelist()
        assert "manifest.json" in namelist
        assert "trust_services_criteria_cc6_cc7_cc8.json" in namelist
        assert "merkle_audit_ledger.json" in namelist
        assert "war_drill_telemetry.json" in namelist
        assert "board_dossier.json" in namelist
        # Check contracts folder
        contract_files = [n for n in namelist if n.startswith("contracts/")]
        assert len(contract_files) >= 4


def test_soc2_fastapi_endpoints(client):
    """Test FastAPI SOC 2 compliance endpoints."""
    # GET /api/compliance/soc2/evidence
    res = client.get("/api/compliance/soc2/evidence")
    assert res.status_code == 200
    data = res.json()
    assert data["status"] == "EVIDENCE_COLLECTED"
    assert "manifest" in data
    assert "trust_services_criteria" in data
    assert data["trust_services_criteria"]["overall_readiness_pct"] == 100.0

    # POST /api/compliance/soc2/generate
    gen_res = client.post("/api/compliance/soc2/generate")
    assert gen_res.status_code == 200
    gen_data = gen_res.json()
    assert gen_data["status"] == "BUNDLE_GENERATED"
    assert gen_data["manifest"]["bundle_size_bytes"] > 0

    # GET /api/compliance/soc2/download
    dl_res = client.get("/api/compliance/soc2/download")
    assert dl_res.status_code == 200
    assert dl_res.headers["content-type"] == "application/zip"
    assert len(dl_res.content) > 1000
