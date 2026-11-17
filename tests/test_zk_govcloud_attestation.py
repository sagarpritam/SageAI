import pytest
from app.services.security.zk_govcloud_attestation import ZkGovCloudAttestationService

def test_zk_govcloud_posture():
    service = ZkGovCloudAttestationService()
    posture = service.get_govcloud_posture()
    assert posture["gateway_id"] == "zk-govcloud-gateway-01"
    assert posture["status"] == "ACCREDITED_CONMON_ACTIVE"
    assert "FedRAMP High" in posture["fedramp_baseline"]
    assert posture["continuous_attestation_score_pct"] > 99.0
    assert posture["total_nist_controls_certified"] >= 300
    assert posture["open_poam_items_count"] == 0

def test_zk_govcloud_controls():
    service = ZkGovCloudAttestationService()
    controls = service.get_nist_controls()
    assert len(controls) >= 4
    c_ids = [c["control_id"] for c in controls]
    assert "AC-2" in c_ids
    assert "SC-13" in c_ids
    assert all(c["zk_proof_status"] == "PROVEN_VALID" for c in controls)

def test_zk_govcloud_proof_generation():
    service = ZkGovCloudAttestationService()
    receipt = service.generate_conmon_proof(target_control="AC-2")
    assert receipt["success"] is True
    assert receipt["proof_id"].startswith("ZK-CONMON-")
    assert receipt["public_input_hash"].startswith("0x")
    assert receipt["zk_proof_hex"].startswith("0x")
    assert receipt["verification_result"] == "VALID_ZERO_KNOWLEDGE_ATTESTATION"
