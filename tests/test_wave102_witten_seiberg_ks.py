from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_witten_chern_simons_routes():
    assert client.get("/api/witten-chern-simons/links").status_code == 200
    res = client.post(
        "/api/witten-chern-simons/evaluate-invariant",
        json={"link_id": "cs-trefoil-01", "level_k": 5},
    )
    assert res.status_code == 200
    assert res.json()["jones_invariant_locked"] is True
    assert client.get("/api/witten-chern-simons/metrics").status_code == 200


def test_seiberg_witten_routes():
    assert client.get("/api/seiberg-witten/manifolds").status_code == 200
    res = client.post(
        "/api/seiberg-witten/evaluate-monopole",
        json={"manifold_id": "sw-k3-01", "spin_c_class": "K_X"},
    )
    assert res.status_code == 200
    assert res.json()["sw_invariant_nonzero"] is True
    assert client.get("/api/seiberg-witten/metrics").status_code == 200


def test_ks_wall_crossing_routes():
    assert client.get("/api/ks-wall-crossing/chambers").status_code == 200
    res = client.post(
        "/api/ks-wall-crossing/evaluate-bps",
        json={"chamber_id": "ks-bridgeland-01", "bps_index": 24},
    )
    assert res.status_code == 200
    assert res.json()["spectrum_generator_invariant"] is True
    assert client.get("/api/ks-wall-crossing/metrics").status_code == 200


def test_planetary_van_allen_routes():
    assert client.get("/api/planetary-van-allen/nodes").status_code == 200
    res = client.post(
        "/api/planetary-van-allen/harvest-belt-power",
        json={"node_id": "vanallen-inner-01", "l_shell": 1.8},
    )
    assert res.status_code == 200
    assert res.json()["nominal_baseload_gw"] == 14.200
    assert client.get("/api/planetary-van-allen/metrics").status_code == 200
