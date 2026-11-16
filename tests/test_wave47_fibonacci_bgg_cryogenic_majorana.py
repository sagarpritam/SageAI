"""
Wave 47 Tests: Non-Abelian Anyon Braiding & Topological Fibonacci Quantum Shield (Cap 161),
BGG Category O Verma Modules & Kazhdan-Lusztig Invariant Shield (Cap 162),
Sub-Kelvin Cryogenic Quantum-Classical Gate Interface & Josephson Flux Qubit Firewall (Cap 163),
and Option B Wave 47: Sovereign Planetary Superconducting Topological Superconductor Majorana Zero Mode Power Grid.
"""

from fastapi.testclient import TestClient

from app.main import app
from app.services.fibonacci_anyon_braiding.fibonacci_anyon_braiding import (
    get_fibonacci_anyon_shield,
)
from app.services.bgg_category_o_shield.bgg_category_o_shield import (
    get_bgg_category_o_shield,
)
from app.services.cryogenic_flux_qubit.cryogenic_flux_qubit import (
    get_cryogenic_flux_qubit_firewall,
)
from app.services.majorana_supergrid_power.majorana_supergrid_power import (
    get_majorana_supergrid_power,
)

client = TestClient(app)


def test_fibonacci_anyon_braiding_endpoints():
    res = client.get("/api/fibonacci-anyon-braiding/braids")
    assert res.status_code == 200
    braids = res.json()["braids"]
    assert len(braids) == 3

    exec_res = client.post(
        "/api/fibonacci-anyon-braiding/execute-braid",
        json={
            "braid_id": braids[0]["braid_id"],
            "generator_index": 1,
            "braid_turns": 8,
            "topological_order_k": 5,
            "braid_gain": 1.2,
        },
    )
    assert exec_res.status_code == 200
    body = exec_res.json()
    assert body["status"] == "ANYON_BRAID_EXECUTED"
    assert body["fault_tolerant_unitary"] is True
    assert body["topological_fidelity_pct"] > 99.99

    metrics = client.get("/api/fibonacci-anyon-braiding/metrics")
    assert metrics.status_code == 200
    assert metrics.json()["active_braid_systems"] == 3


def test_bgg_category_o_endpoints():
    res = client.get("/api/bgg-category-o-shield/modules")
    assert res.status_code == 200
    modules = res.json()["modules"]
    assert len(modules) == 3

    seal = client.post(
        "/api/bgg-category-o-shield/seal-verma",
        json={
            "module_id": modules[0]["module_id"],
            "weyl_length": 4,
            "polynomial_deg_q": 2,
            "filtration_steps": 10,
            "kl_amplification": 1.5,
        },
    )
    assert seal.status_code == 200
    body = seal.json()
    assert body["status"] == "VERMA_MODULE_SEALED"
    assert body["verma_module_shielded"] is True
    assert body["bgg_reciprocity_fidelity_pct"] > 99.99

    metrics = client.get("/api/bgg-category-o-shield/metrics")
    assert metrics.status_code == 200
    assert metrics.json()["active_category_o_blocks"] == 3


def test_cryogenic_flux_qubit_endpoints():
    res = client.get("/api/cryogenic-flux-qubit/qubits")
    assert res.status_code == 200
    qubits = res.json()["qubits"]
    assert len(qubits) == 3

    clamp = client.post(
        "/api/cryogenic-flux-qubit/clamp-phase-slip",
        json={
            "qubit_id": qubits[0]["qubit_id"],
            "magnetic_flux_bias_phi0": 0.5,
            "microwave_attenuation_db": 60.0,
            "pump_frequency_ghz": 6.45,
            "superconducting_gain": 1.2,
        },
    )
    assert clamp.status_code == 200
    body = clamp.json()
    assert body["status"] == "PHASE_SLIP_CLAMPED"
    assert body["quantum_phase_slip_clamped"] is True
    assert body["flux_confinement_pct"] > 99.99

    metrics = client.get("/api/cryogenic-flux-qubit/metrics")
    assert metrics.status_code == 200
    assert metrics.json()["active_cryo_enclaves"] == 3


def test_majorana_supergrid_endpoints():
    res = client.get("/api/majorana-supergrid-power/arrays")
    assert res.status_code == 200
    arrays = res.json()["arrays"]
    assert len(arrays) == 3

    harvest = client.post(
        "/api/majorana-supergrid-power/harvest-majorana",
        json={
            "array_id": arrays[0]["array_id"],
            "zeeman_field_tesla": 1.5,
            "chemical_potential_mu_mev": 0.5,
            "supercurrent_bias_ma": 5.0,
            "grid_gain": 1.2,
        },
    )
    assert harvest.status_code == 200
    body = harvest.json()
    assert body["grid_stabilization_status"] == "MAJORANA_ZERO_MODE_HARVESTED"
    assert body["quantized_conductance_g0"] == "2e^2/h"
    assert body["harvested_power_mw"] > 8000.0

    metrics = client.get("/api/majorana-supergrid-power/metrics")
    assert metrics.status_code == 200
    assert metrics.json()["active_majorana_arrays"] == 3


def test_wave47_error_handling():
    # 404s
    assert client.post("/api/fibonacci-anyon-braiding/execute-braid", json={"braid_id": "BAD"}).status_code == 404
    assert client.post("/api/bgg-category-o-shield/seal-verma", json={"module_id": "BAD"}).status_code == 404
    assert client.post("/api/cryogenic-flux-qubit/clamp-phase-slip", json={"qubit_id": "BAD"}).status_code == 404
    assert client.post("/api/majorana-supergrid-power/harvest-majorana", json={"array_id": "BAD"}).status_code == 404

    # 422 validation
    assert client.post("/api/fibonacci-anyon-braiding/execute-braid", json={"braid_id": "ANYON-FIB-4STRAND-01", "braid_turns": -1}).status_code == 422


def test_wave47_singletons():
    assert get_fibonacci_anyon_shield() is get_fibonacci_anyon_shield()
    assert get_bgg_category_o_shield() is get_bgg_category_o_shield()
    assert get_cryogenic_flux_qubit_firewall() is get_cryogenic_flux_qubit_firewall()
    assert get_majorana_supergrid_power() is get_majorana_supergrid_power()

