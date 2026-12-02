from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_sarkisov_link_routes():
    assert client.get("/api/sarkisov-link/links").status_code == 200
    res = client.post(
        "/api/sarkisov-link/evaluate-link",
        json={"link_id": "t-link", "link_type": "Type_II", "degree_drop": 3},
    )
    assert res.status_code == 200
    assert res.json()["factorized"] is True
    assert client.get("/api/sarkisov-link/metrics").status_code == 200


def test_iskovskikh_manin_routes():
    assert client.get("/api/iskovskikh-manin/quartics").status_code == 200
    res = client.post(
        "/api/iskovskikh-manin/evaluate-quartic",
        json={"quartic_id": "t-q", "degree": 4},
    )
    assert res.status_code == 200
    assert res.json()["non_rational"] is True
    assert client.get("/api/iskovskikh-manin/metrics").status_code == 200


def test_clemens_griffiths_routes():
    assert client.get("/api/clemens-griffiths/jacobians").status_code == 200
    res = client.post(
        "/api/clemens-griffiths/evaluate-jacobian",
        json={"jacobian_id": "t-j", "h21_dimension": 5},
    )
    assert res.status_code == 200
    assert res.json()["non_rational_cubic"] is True
    assert client.get("/api/clemens-griffiths/metrics").status_code == 200


def test_planetary_icme_routes():
    assert client.get("/api/planetary-icme/nodes").status_code == 200
    res = client.post(
        "/api/planetary-icme/harvest-icme-power",
        json={"node_id": "icme-sheath-01", "bz_nt": -20.0},
    )
    assert res.status_code == 200
    assert res.json()["nominal_baseload_gw"] == 13.400
    assert client.get("/api/planetary-icme/metrics").status_code == 200
