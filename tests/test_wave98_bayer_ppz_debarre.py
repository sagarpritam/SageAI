from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_bayer_macri_routes():
    assert client.get("/api/bayer-macri/moduli").status_code == 200
    res = client.post(
        "/api/bayer-macri/evaluate-stability",
        json={"moduli_id": "t-bm", "mukai_vector_sq": 4},
    )
    assert res.status_code == 200
    assert res.json()["bridgeland_stable"] is True
    assert client.get("/api/bayer-macri/metrics").status_code == 200


def test_ppz_k3_routes():
    assert client.get("/api/ppz-k3/categories").status_code == 200
    res = client.post(
        "/api/ppz-k3/evaluate-category", json={"category_id": "t-ppz", "serre_dim": 2}
    )
    assert res.status_code == 200
    assert res.json()["stability_exists"] is True
    assert client.get("/api/ppz-k3/metrics").status_code == 200


def test_debarre_gm_routes():
    assert client.get("/api/debarre-gm/varieties").status_code == 200
    res = client.post(
        "/api/debarre-gm/evaluate-gm", json={"variety_id": "t-gm", "dimension": 5}
    )
    assert res.status_code == 200
    assert res.json()["epw_sextic_dual"] is True
    assert client.get("/api/debarre-gm/metrics").status_code == 200


def test_planetary_dust_lorentz_routes():
    assert client.get("/api/planetary-dust-lorentz/nodes").status_code == 200
    res = client.post(
        "/api/planetary-dust-lorentz/harvest-lorentz-power",
        json={"node_id": "dust-lorentz-01", "charge_to_mass": 1.90},
    )
    assert res.status_code == 200
    assert res.json()["nominal_baseload_gw"] == 13.800
    assert client.get("/api/planetary-dust-lorentz/metrics").status_code == 200
