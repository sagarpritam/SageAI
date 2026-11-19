import pytest
from app.services.infrastructure.topological_quantum_memory import TopologicalQuantumMemoryService


@pytest.fixture
def service(tmp_path):
    ledger = tmp_path / "topological_quantum_memory_ledger.json"
    return TopologicalQuantumMemoryService(ledger_path=ledger)


def test_topological_quantum_memory_telemetry_and_banks(service):
    tel = service.get_telemetry()
    assert tel["substrate_id"] == "TQMA-FIBONACCI-BRAID-01"
    assert tel["logical_qubit_capacity"] == 10000000
    assert tel["surface_code_distance"] == 31
    assert tel["non_abelian_braid_error_rate"] > 0
    assert tel["active_memory_banks"] == 4

    banks = service.list_banks()
    assert len(banks) == 4
    assert banks[0]["bank_id"] == "TQMA-BANK-ALPHA"
    assert banks[0]["status"] == "BRAID_TOPOLOGY_LOCKED"


def test_braid_qubits(service):
    op = service.braid_qubits(
        bank_id="TQMA-BANK-ALPHA",
        qubits_to_braid=600000,
        braid_sequence="SIGMA_1_SIGMA_2_INV_FIBONACCI",
    )
    assert op["operation_id"].startswith("BRAID-OP-")
    assert op["status"] == "ANYONS_BRAIDED_COHERENT"
    assert op["qubits_braided"] == 600000
    assert op["fidelity_achieved_pct"] > 99.9

    banks = service.list_banks()
    alpha = next(b for b in banks if b["bank_id"] == "TQMA-BANK-ALPHA")
    assert alpha["anyon_pairs_braided"] > 14200000
