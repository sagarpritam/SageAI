from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_kuznetsov_hpd_routes():
    assert client.get("/api/kuznetsov-hpd/categories").status_code == 200
    res = client.post(
        "/api/kuznetsov-hpd/evaluate-hpd",
        json={"category_id": "t-hpd", "lefschetz_length": 4},
    )
    assert res.status_code == 200
    assert res.json()["hpd_dual_exists"] is True
    assert client.get("/api/kuznetsov-hpd/metrics").status_code == 200


def test_addington_thomas_routes():
    assert client.get("/api/addington-thomas/fourfolds").status_code == 200
    res = client.post(
        "/api/addington-thomas/evaluate-k3",
        json={"fourfold_id": "t-at", "discriminant_d": 38},
    )
    assert res.status_code == 200
    assert res.json()["k3_associated"] is True
    assert client.get("/api/addington-thomas/metrics").status_code == 200


def test_hassett_nl_routes():
    assert client.get("/api/hassett-nl/divisors").status_code == 200
    res = client.post(
        "/api/hassett-nl/evaluate-divisor",
        json={"divisor_id": "t-nl", "discriminant_d": 42},
    )
    assert res.status_code == 200
    assert res.json()["admissible"] is True
    assert client.get("/api/hassett-nl/metrics").status_code == 200


def test_planetary_heliotail_routes():
    assert client.get("/api/planetary-heliotail/nodes").status_code == 200
    res = client.post(
        "/api/planetary-heliotail/harvest-heliotail-power",
        json={"node_id": "heliotail-port-01", "lyman_rayleighs": 860.0},
    )
    assert res.status_code == 200
    assert res.json()["nominal_baseload_gw"] == 13.700
    assert client.get("/api/planetary-heliotail/metrics").status_code == 200
