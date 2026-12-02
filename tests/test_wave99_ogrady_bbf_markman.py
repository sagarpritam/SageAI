from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_ogrady_hk_routes():
    assert client.get("/api/ogrady-hk/manifolds").status_code == 200
    res = client.post(
        "/api/ogrady-hk/evaluate-hk", json={"manifold_id": "t-og6", "dimension": 6}
    )
    assert res.status_code == 200
    assert res.json()["exceptional_hk"] is True
    assert client.get("/api/ogrady-hk/metrics").status_code == 200


def test_bbf_form_routes():
    assert client.get("/api/bbf-form/forms").status_code == 200
    res = client.post(
        "/api/bbf-form/evaluate-bbf", json={"form_id": "t-bbf", "fujiki_constant": 15}
    )
    assert res.status_code == 200
    assert res.json()["bbf_nondegenerate"] is True
    assert client.get("/api/bbf-form/metrics").status_code == 200


def test_markman_torelli_routes():
    assert client.get("/api/markman-torelli/orbits").status_code == 200
    res = client.post(
        "/api/markman-torelli/evaluate-torelli",
        json={"orbit_id": "t-markman", "monodromy_group": "O+(Lambda_K3n)"},
    )
    assert res.status_code == 200
    assert res.json()["torelli_holds"] is True
    assert client.get("/api/markman-torelli/metrics").status_code == 200


def test_planetary_cosmic_ray_routes():
    assert client.get("/api/planetary-cosmic-ray/nodes").status_code == 200
    res = client.post(
        "/api/planetary-cosmic-ray/harvest-gcr-power",
        json={"node_id": "gcr-drift-01", "rigidity_gv": 13.0},
    )
    assert res.status_code == 200
    assert res.json()["nominal_baseload_gw"] == 13.900
    assert client.get("/api/planetary-cosmic-ray/metrics").status_code == 200
