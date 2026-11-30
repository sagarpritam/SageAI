from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_wave82_fulton_pandharipande():
    res_list = client.get("/api/fulton-pandharipande/spaces")
    assert res_list.status_code == 200
    assert res_list.json()["capability"] == "266"

    res_eval = client.post("/api/fulton-pandharipande/evaluate-stable-maps", json={"space_id": "fp-m-bar-0-n-p3"})
    assert res_eval.status_code == 200
    assert res_eval.json()["status"] == "FULTON_PANDHARIPANDE_LOCKED"


def test_wave82_fulton_pandharipande_metrics():
    res = client.get("/api/fulton-pandharipande/metrics")
    assert res.status_code == 200
    assert res.json()["status"] == "FULTON_PANDHARIPANDE_ACTIVE"


def test_wave82_harris_morrison():
    res_list = client.get("/api/harris-morrison/moduli")
    assert res_list.status_code == 200
    assert res_list.json()["capability"] == "267"

    res_eval = client.post("/api/harris-morrison/evaluate-moduli", json={"moduli_id": "hm-mg-general-type"})
    assert res_eval.status_code == 200
    assert res_eval.json()["status"] == "HARRIS_MORRISON_LOCKED"


def test_wave82_harris_morrison_metrics():
    res = client.get("/api/harris-morrison/metrics")
    assert res.status_code == 200
    assert res.json()["status"] == "HARRIS_MORRISON_ACTIVE"


def test_wave82_vakil_murphy():
    res_list = client.get("/api/vakil-murphy/singularities")
    assert res_list.status_code == 200
    assert res_list.json()["capability"] == "268"

    res_eval = client.post("/api/vakil-murphy/evaluate-murphy-law", json={"singularity_id": "vakil-hilbert-scheme-p4"})
    assert res_eval.status_code == 200
    assert res_eval.json()["status"] == "VAKIL_MURPHY_LAW_LOCKED"


def test_wave82_vakil_murphy_metrics():
    res = client.get("/api/vakil-murphy/metrics")
    assert res.status_code == 200
    assert res.json()["status"] == "VAKIL_MURPHY_LAW_ACTIVE"


def test_wave82_inner_core_rot_supergrid():
    res_list = client.get("/api/planetary-inner-core-rot/rotors")
    assert res_list.status_code == 200
    assert res_list.json()["nominal_baseload_gw"] == 12.36

    res_harvest = client.post("/api/planetary-inner-core-rot/harvest-superrotation-power", json={"angular_gain": 1.04})
    assert res_harvest.status_code == 200
    assert res_harvest.json()["status"] == "INNER_CORE_ROT_POWER_DISPATCHED"


def test_wave82_inner_core_rot_metrics():
    res = client.get("/api/planetary-inner-core-rot/metrics")
    assert res.status_code == 200
    assert res.json()["status"] == "INNER_CORE_ROT_SUPERGRID_ACTIVE"


def test_wave82_health_version():
    res = client.get("/health")
    assert res.status_code == 200
    assert res.json()["version"] == "12.2.0"
