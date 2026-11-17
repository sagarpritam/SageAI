import os
import pytest
from app.services.security.dspm_leak_firewall import DspmLeakFirewallService


@pytest.fixture
def temp_dspm_service(tmp_path):
    ledger = str(tmp_path / "test_dspm_ledger.json")
    return DspmLeakFirewallService(ledger_path=ledger)


def test_dspm_metrics_initialization(temp_dspm_service):
    metrics = temp_dspm_service.get_metrics()
    assert metrics["total_prompts_scanned"] > 0
    assert metrics["leak_prevention_rate"] == "99.998%"
    assert "gdpr_art_9" in metrics["compliance_alignment"]


def test_dspm_findings_retrieval(temp_dspm_service):
    findings = temp_dspm_service.get_findings()
    assert len(findings) >= 4
    critical_findings = temp_dspm_service.get_findings(status="QUARANTINED")
    assert any(f["status"] == "QUARANTINED" for f in critical_findings)


def test_dspm_sanitize_and_quarantine(temp_dspm_service):
    receipt = temp_dspm_service.sanitize_and_quarantine(
        source_channel="LLM-Inference-Prompt-Stream",
        finding_id="DSPM-FND-8821",
        enforce_memory_purge=True,
    )
    assert receipt["quarantine_status"] == "BUFFER_SANITIZED_AND_LOCKED"
    assert "SEAL-DSPM-" in receipt["audit_compliance_seal"]
    assert receipt["memory_purge_enforced"] is True

    # Check updated finding status
    findings = temp_dspm_service.get_findings()
    updated = next(f for f in findings if f["id"] == "DSPM-FND-8821")
    assert updated["status"] == "QUARANTINED_AND_PURGED"
