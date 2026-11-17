"""
Unit tests for Autonomous Continuous Post-Quantum Firmware Attestation & Hardware Root-of-Trust (RoT) TPM/DICE Sentinel
"""

import pytest
from app.services.security.firmware_rot_attestation import firmware_rot_service


def test_firmware_rot_metrics():
    metrics = firmware_rot_service.get_metrics()
    assert isinstance(metrics, dict)
    assert metrics.get("total_nodes_monitored", 0) >= 3840
    assert metrics.get("verified_attestation_rate", 0) > 99.0
    assert metrics.get("firmware_drift_events") == 0
    assert "NIST SP 800-193" in metrics.get("nist_compliance", "")


def test_firmware_rot_enclaves():
    enclaves = firmware_rot_service.get_enclaves()
    assert isinstance(enclaves, list)
    assert len(enclaves) >= 4
    first = enclaves[0]
    assert "node_id" in first
    assert "hardware_silicon" in first
    assert "pcr_composite_hash" in first
    assert first["status"] == "VERIFIED"


def test_firmware_rot_attest_node():
    receipt = firmware_rot_service.attest_node(node_id="node-rot-01", nonce="challenge-test-nonce-123")
    assert receipt["node_id"] == "node-rot-01"
    assert receipt["pcr_valid"] is True
    assert receipt["signature_verified"] is True
    assert receipt["status"] == "COMPLIANT_NIST_SP_800_193"
    assert "receipt_id" in receipt
