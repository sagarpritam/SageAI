"""
Unit tests for Continuous SOC 2 Type II, ISO 27001 & FedRAMP High Automated Evidence Auditor
"""

import pytest
from app.services.security.continuous_compliance_auditor import continuous_compliance_service


def test_continuous_compliance_posture():
    posture = continuous_compliance_service.get_posture()
    assert isinstance(posture, dict)
    assert posture.get("overall_compliance_score_pct", 0) > 95.0
    assert posture.get("frameworks_evaluated_count", 0) >= 4
    assert posture.get("zero_trust_attestation_status") == "CERTIFIED_CURRENT"


def test_continuous_compliance_frameworks():
    frameworks = continuous_compliance_service.get_frameworks()
    assert isinstance(frameworks, list)
    assert len(frameworks) >= 4
    first = frameworks[0]
    assert "framework_id" in first
    assert "framework_name" in first
    assert "controls_count" in first
    assert first["status"] == "CONTINUOUSLY_CERTIFIED"


def test_continuous_compliance_collect_evidence():
    receipt = continuous_compliance_service.collect_evidence(framework_id="soc2-type2")
    assert receipt["framework_id"] == "soc2-type2"
    assert receipt["status"] == "COLLECTION_SEALED"
    assert receipt["auditor_notified"] is True
    assert "evidence_bundle_hash" in receipt
    assert "merkle_verification_root" in receipt
