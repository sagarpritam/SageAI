import pytest
from app.services.security.quantum_rng_sentinel import QuantumRngSentinelService

def test_quantum_rng_entropy_posture():
    service = QuantumRngSentinelService()
    posture = service.get_entropy_posture()
    assert posture["pool_id"] == "qrng-entropy-pool-alpha"
    assert posture["status"] == "NOMINAL"
    assert posture["min_entropy_bits_per_byte"] >= 7.99
    assert posture["nist_sp800_90b_compliant"] is True
    assert posture["entropy_generation_rate_gbps"] > 0
    assert len(posture["consumers"]) > 0

def test_quantum_rng_devices():
    service = QuantumRngSentinelService()
    devices = service.get_hardware_devices()
    assert len(devices) >= 4
    device_ids = [d["device_id"] for d in devices]
    assert "qrng-hw-us-east-1" in device_ids
    assert all(d["health_state"] == "HEALTHY" for d in devices)

def test_quantum_rng_reseed():
    service = QuantumRngSentinelService()
    receipt = service.reseed_entropy_pool(
        source_device_id="qrng-hw-us-east-1",
        bytes_to_inject=134217728
    )
    assert receipt["success"] is True
    assert receipt["bytes_injected"] == 134217728
    assert receipt["min_entropy"] >= 7.99
    assert len(receipt["digest_sha256"]) == 64
    assert receipt["pool_status"] == "OPTIMAL_RESEEDED"
