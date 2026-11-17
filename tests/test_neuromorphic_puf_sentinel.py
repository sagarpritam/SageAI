import pytest
from app.services.security.neuromorphic_puf_sentinel import NeuromorphicPufSentinelService

def test_puf_posture():
    service = NeuromorphicPufSentinelService()
    posture = service.get_puf_posture()
    assert posture["sentinel_id"] == "puf-sentinel-silicon-mesh-01"
    assert posture["status"] == "QUANTUM_ENTROPY_LOCKED_ACTIVE"
    assert "3nm GAA-FET" in posture["silicon_technology_node"]
    assert posture["silicon_uniqueness_score_pct"] > 99.9
    assert posture["zero_cloning_guarantee"] is True
    assert posture["total_enrolled_devices"] >= 40

def test_puf_devices():
    service = NeuromorphicPufSentinelService()
    devices = service.get_devices()
    assert len(devices) >= 4
    d_ids = [d["device_id"] for d in devices]
    assert "puf-dev-us-east-01" in d_ids
    assert "puf-dev-eu-west-01" in d_ids
    assert all(d["status"] == "VERIFIED_PHYSICAL_PUF" for d in devices)

def test_puf_challenge():
    service = NeuromorphicPufSentinelService()
    receipt = service.challenge_device(device_id="puf-dev-us-east-01")
    assert receipt["success"] is True
    assert receipt["receipt_id"].startswith("PUF-CHLG-")
    assert receipt["challenge_nonce"].startswith("0x")
    assert receipt["response_digest"].startswith("0x")
    assert receipt["authenticity_verdict"] == "GENUINE_SILICON_ORIGIN_VERIFIED"
    assert receipt["status"] == "CHALLENGE_RESPONSE_AUTHENTICATED"
