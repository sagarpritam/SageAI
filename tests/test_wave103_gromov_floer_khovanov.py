from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_gromov_witten_routes():
    assert client.get("/api/gromov-witten/curves").status_code == 200
    res = client.post(
        "/api/gromov-witten/evaluate-quantum-product",
        json={"curve_id": "gw-genus0-01", "genus": 1},
    )
    assert res.status_code == 200
    assert res.json()["wdvv_associative"] is True
    assert client.get("/api/gromov-witten/metrics").status_code == 200


def test_floer_homology_routes():
    assert client.get("/api/floer-homology/lagrangians").status_code == 200
    res = client.post(
        "/api/floer-homology/evaluate-floer",
        json={"lagrangian_id": "floer-torus-01", "maslov_index": 2},
    )
    assert res.status_code == 200
    assert res.json()["d_squared_zero"] is True
    assert client.get("/api/floer-homology/metrics").status_code == 200


def test_khovanov_homology_routes():
    assert client.get("/api/khovanov-homology/knots").status_code == 200
    res = client.post(
        "/api/khovanov-homology/evaluate-khovanov",
        json={"knot_id": "khov-figure8-01", "crossings": 4},
    )
    assert res.status_code == 200
    assert res.json()["s_invariant_valid"] is True
    assert client.get("/api/khovanov-homology/metrics").status_code == 200


def test_planetary_schumann_grid_routes():
    assert client.get("/api/planetary-schumann-grid/nodes").status_code == 200
    res = client.post(
        "/api/planetary-schumann-grid/harvest-schumann-power",
        json={"node_id": "schumann-elf-783-01", "harmonic_hz": 7.83},
    )
    assert res.status_code == 200
    assert res.json()["nominal_baseload_gw"] == 14.300
    assert client.get("/api/planetary-schumann-grid/metrics").status_code == 200
