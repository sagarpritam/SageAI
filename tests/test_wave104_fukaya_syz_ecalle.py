from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_fukaya_ainf_routes():
    assert client.get("/api/fukaya-ainf/objects").status_code == 200
    res = client.post(
        "/api/fukaya-ainf/evaluate-massey",
        json={"object_id": "fukaya-lag-01", "arity": 4},
    )
    assert res.status_code == 200
    assert res.json()["ainf_relations_hold"] is True
    assert client.get("/api/fukaya-ainf/metrics").status_code == 200


def test_syz_mirror_routes():
    assert client.get("/api/syz-mirror/fibrations").status_code == 200
    res = client.post(
        "/api/syz-mirror/evaluate-mirror",
        json={"fibration_id": "syz-slag-t3-01", "fiber_dim": 3},
    )
    assert res.status_code == 200
    assert res.json()["special_lagrangian_dual"] is True
    assert client.get("/api/syz-mirror/metrics").status_code == 200


def test_resurgent_ecalle_routes():
    assert client.get("/api/resurgent-ecalle/transseries").status_code == 200
    res = client.post(
        "/api/resurgent-ecalle/evaluate-stokes",
        json={"series_id": "ecalle-borel-01", "borel_radius": 1.25},
    )
    assert res.status_code == 200
    assert res.json()["stokes_automorphism_balanced"] is True
    assert client.get("/api/resurgent-ecalle/metrics").status_code == 200


def test_planetary_geodynamo_routes():
    assert client.get("/api/planetary-geodynamo/nodes").status_code == 200
    res = client.post(
        "/api/planetary-geodynamo/harvest-geodynamo-power",
        json={"node_id": "geodynamo-cmb-01", "elsasser_number": 1.8},
    )
    assert res.status_code == 200
    assert res.json()["nominal_baseload_gw"] == 14.400
    assert client.get("/api/planetary-geodynamo/metrics").status_code == 200
