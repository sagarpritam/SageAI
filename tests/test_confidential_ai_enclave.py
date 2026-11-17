import pytest
from app.services.security.confidential_ai_enclave import ConfidentialAiEnclaveService

def test_confidential_ai_posture():
    service = ConfidentialAiEnclaveService()
    posture = service.get_enclave_posture()
    assert posture["enclave_id"] == "cc-ai-h100-enclave-mesh-01"
    assert posture["status"] == "HARDWARE_SEALED_ACTIVE"
    assert "NVIDIA H100" in posture["gpu_architecture"]
    assert posture["enclave_integrity_score_pct"] > 99.0
    assert posture["zero_plaintext_leakage_verified"] is True
    assert posture["total_confidential_gpus"] >= 32

def test_confidential_ai_clusters():
    service = ConfidentialAiEnclaveService()
    clusters = service.get_clusters()
    assert len(clusters) >= 3
    c_ids = [c["cluster_id"] for c in clusters]
    assert "cc-cluster-us-east-h100" in c_ids
    assert "cc-cluster-eu-central-h100" in c_ids
    assert all(c["attestation_status"] == "ATTESTED_SPDM_VALID" for c in clusters)

def test_confidential_ai_attest():
    service = ConfidentialAiEnclaveService()
    receipt = service.attest_enclave_node(cluster_id="cc-cluster-us-east-h100")
    assert receipt["success"] is True
    assert receipt["receipt_id"].startswith("CC-ATTEST-")
    assert receipt["spdm_cert_chain_hash"].startswith("0x")
    assert receipt["status"] == "ENCLAVE_CRYPTOGRAPHICALLY_SEALED"
