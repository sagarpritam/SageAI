from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_wave80_dubrovin_frobenius():
    res_list = client.get("/api/dubrovin-frobenius/manifolds")
    assert res_list.status_code == 200
    assert res_list.json()["capability"] == "260"

    res_eval = client.post("/api/dubrovin-frobenius/evaluate-frobenius", json={"manifold_id": "dubrovin-wdvv-an"})
    assert res_eval.status_code == 200
    assert res_eval.json()["status"] == "DUBROVIN_FROBENIUS_LOCKED"


def test_wave80_dubrovin_frobenius_metrics():
    res = client.get("/api/dubrovin-frobenius/metrics")
    assert res.status_code == 200
    assert res.json()["status"] == "DUBROVIN_FROBENIUS_ACTIVE"


def test_wave80_okounkov_pandharipande():
    res_list = client.get("/api/okounkov-pandharipande/correspondences")
    assert res_list.status_code == 200
    assert res_list.json()["capability"] == "261"

    res_eval = client.post("/api/okounkov-pandharipande/evaluate-gw-hurwitz", json={"correspondence_id": "op-gw-hurwitz-p1"})
    assert res_eval.status_code == 200
    assert res_eval.json()["status"] == "OKOUNOV_PANDHARIPANDE_LOCKED"


def test_wave80_okounkov_pandharipande_metrics():
    res = client.get("/api/okounkov-pandharipande/metrics")
    assert res.status_code == 200
    assert res.json()["status"] == "OKOUNOV_PANDHARIPANDE_ACTIVE"


def test_wave80_maulik_nekovar():
    res_list = client.get("/api/maulik-nekovar/vertices")
    assert res_list.status_code == 200
    assert res_list.json()["capability"] == "262"

    res_eval = client.post("/api/maulik-nekovar/evaluate-dt-pt", json={"vertex_id": "mnop-dt-pt-calabi-yau"})
    assert res_eval.status_code == 200
    assert res_eval.json()["status"] == "MAULIK_NEKOVAR_DT_PT_LOCKED"


def test_wave80_maulik_nekovar_metrics():
    res = client.get("/api/maulik-nekovar/metrics")
    assert res.status_code == 200
    assert res.json()["status"] == "MAULIK_NEKOVAR_DT_PT_ACTIVE"


def test_wave80_telluric_supergrid():
    res_list = client.get("/api/planetary-telluric/grids")
    assert res_list.status_code == 200
    assert res_list.json()["nominal_baseload_gw"] == 12.2

    res_harvest = client.post("/api/planetary-telluric/harvest-telluric-power", json={"induction_gain": 1.04})
    assert res_harvest.status_code == 200
    assert res_harvest.json()["status"] == "TELLURIC_POWER_DISPATCHED"


def test_wave80_telluric_metrics():
    res = client.get("/api/planetary-telluric/metrics")
    assert res.status_code == 200
    assert res.json()["status"] == "TELLURIC_SUPERGRID_ACTIVE"


def test_wave80_health_version():
    res = client.get("/health")
    assert res.status_code == 200
    assert res.json()["version"] == "12.0.0"
