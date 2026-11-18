import pytest
from app.services.security.quantum_cryptanalytic_sandbox import QuantumCryptanalyticSandboxService


@pytest.fixture
def pqc_service():
    return QuantumCryptanalyticSandboxService()


def test_get_posture(pqc_service):
    posture = pqc_service.get_posture()
    assert posture["sandbox_id"] == "pqc-quantum-cryptanalysis-sandbox-01"
    assert posture["status"] == "FAULT_TOLERANT_EMULATION_ACTIVE"
    assert posture["logical_qubits_emulated"] >= 2048
    assert posture["kyber_lattice_dimension"] == 1024
    assert posture["dilithium_security_level"] == "NIST_LEVEL_5"
    assert posture["evaluated_pqc_suites"] >= 10


def test_list_algorithms(pqc_service):
    algos = pqc_service.list_algorithms()
    assert isinstance(algos, list)
    assert len(algos) >= 4
    algo_ids = [a["algorithm_id"] for a in algos]
    assert "pqc-algo-kyber-1024" in algo_ids
    assert "pqc-algo-dilithium-5" in algo_ids


def test_reratchet_keys(pqc_service):
    res = pqc_service.reratchet_keys("pqc-algo-kyber-1024", entropy_seed="0x4f8a12c9b63d7e108529aa")
    assert res["success"] is True
    assert res["receipt_id"].startswith("PQC-RATCHET-")
    assert res["algorithm_id"] == "pqc-algo-kyber-1024"
    assert res["epoch_rotation_index"] == 4411
    assert res["status"] == "POST_QUANTUM_KEYS_RATCHETED"
