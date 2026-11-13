"""
Wave 46 Tests: Categorified Khovanov-Rozansky gl(N) Link Homology Firewall (Cap 158),
Perverse Sheaf, Intersection Cohomology & Deligne-Lusztig Character Shield (Cap 159),
Tannakian Duality, Motivic Galois Group & Period Lattice Shield (Cap 160),
and Option B Wave 46: Sovereign Planetary Superconducting Exciton-Polariton Supergrid.
"""

from fastapi.testclient import TestClient

from app.main import app
from app.services.khovanov_rozansky_homology.khovanov_rozansky_homology import (
    get_khovanov_rozansky_firewall,
)
from app.services.perverse_sheaf_deligne.perverse_sheaf_deligne import (
    get_perverse_sheaf_deligne_shield,
)
from app.services.polariton_bec_supergrid.polariton_bec_supergrid import (
    get_polariton_bec_supergrid,
)
from app.services.tannakian_motivic_shield.tannakian_motivic_shield import (
    get_tannakian_motivic_shield,
)

client = TestClient(app)


def test_khovanov_rozansky_homology_endpoints():
    res = client.get("/api/khovanov-rozansky-homology/complexes")
    assert res.status_code == 200
    complexes = res.json()["complexes"]
    assert len(complexes) == 3

    seal = client.post(
        "/api/khovanov-rozansky-homology/seal-rozansky",
        json={
            "complex_id": complexes[0]["complex_id"],
            "lie_algebra_n": 3,
            "crossing_number": 6,
            "filtration_depth": 8,
            "kr_gain": 1.6,
        },
    )
    assert seal.status_code == 200
    body = seal.json()
    assert body["status"] == "KHOVANOV_ROZANSKY_SEALED"
    assert body["kr_complex_locked"] is True
    assert body["categorified_unitarity_pct"] > 99.99

    metrics = client.get("/api/khovanov-rozansky-homology/metrics")
    assert metrics.status_code == 200
    assert metrics.json()["active_kr_complexes"] == 3


def test_perverse_sheaf_deligne_endpoints():
    res = client.get("/api/perverse-sheaf-deligne/strata")
    assert res.status_code == 200
    strata = res.json()["strata"]
    assert len(strata) == 3

    seal = client.post(
        "/api/perverse-sheaf-deligne/seal-perverse",
        json={
            "stratum_id": strata[0]["stratum_id"],
            "variety_dimension": 6,
            "strata_depth": 8,
            "frobenius_weight": 4,
            "perverse_gain": 1.6,
        },
    )
    assert seal.status_code == 200
    body = seal.json()
    assert body["status"] == "PERVERSE_SHEAF_SEALED"
    assert body["perverse_sheaf_locked"] is True
    assert body["perverse_unitarity_pct"] > 99.99

    metrics = client.get("/api/perverse-sheaf-deligne/metrics")
    assert metrics.status_code == 200
    assert metrics.json()["active_perverse_strata"] == 3


def test_tannakian_motivic_shield_endpoints():
    res = client.get("/api/tannakian-motivic-shield/categories")
    assert res.status_code == 200
    categories = res.json()["categories"]
    assert len(categories) == 3

    seal = client.post(
        "/api/tannakian-motivic-shield/seal-tannakian",
        json={
            "category_id": categories[0]["category_id"],
            "tannakian_rank": 4,
            "period_dimension": 8,
            "hodge_weight": 2,
            "tannakian_gain": 1.6,
        },
    )
    assert seal.status_code == 200
    body = seal.json()
    assert body["status"] == "TANNAKIAN_MOTIVIC_SEALED"
    assert body["tannakian_category_locked"] is True
    assert body["motivic_unitarity_pct"] > 99.99

    metrics = client.get("/api/tannakian-motivic-shield/metrics")
    assert metrics.status_code == 200
    assert metrics.json()["active_tannakian_categories"] == 3


def test_polariton_bec_supergrid_endpoints():
    res = client.get("/api/polariton-bec-supergrid/arrays")
    assert res.status_code == 200
    arrays = res.json()["arrays"]
    assert len(arrays) == 3

    harvest = client.post(
        "/api/polariton-bec-supergrid/harvest-polariton",
        json={
            "array_id": arrays[0]["array_id"],
            "condensate_density": 4.8e14,
            "detuning_mev": 0.0,
            "pump_power_mw": 350.0,
        },
    )
    assert harvest.status_code == 200
    body = harvest.json()
    assert body["status"] == "POLARITON_SUPERGRID_HARVESTED"
    assert body["polariton_superfluid_locked"] is True
    assert body["zero_fossil_carbon"] is True
    assert body["zero_fissile_waste"] is True
    assert body["net_power_output_gw"] > 300.0

    metrics = client.get("/api/polariton-bec-supergrid/metrics")
    assert metrics.status_code == 200
    assert metrics.json()["active_polariton_arrays"] == 3


def test_wave46_404_error_handling():
    assert (
        client.post(
            "/api/khovanov-rozansky-homology/seal-rozansky",
            json={"complex_id": "UNKNOWN-COMPLEX"},
        ).status_code
        == 404
    )
    assert (
        client.post(
            "/api/perverse-sheaf-deligne/seal-perverse",
            json={"stratum_id": "UNKNOWN-STRATUM"},
        ).status_code
        == 404
    )
    assert (
        client.post(
            "/api/tannakian-motivic-shield/seal-tannakian",
            json={"category_id": "UNKNOWN-CATEGORY"},
        ).status_code
        == 404
    )
    assert (
        client.post(
            "/api/polariton-bec-supergrid/harvest-polariton",
            json={"array_id": "UNKNOWN-ARRAY"},
        ).status_code
        == 404
    )


def test_wave46_service_singletons():
    assert get_khovanov_rozansky_firewall() is get_khovanov_rozansky_firewall()
    assert get_perverse_sheaf_deligne_shield() is get_perverse_sheaf_deligne_shield()
    assert get_tannakian_motivic_shield() is get_tannakian_motivic_shield()
    assert get_polariton_bec_supergrid() is get_polariton_bec_supergrid()
