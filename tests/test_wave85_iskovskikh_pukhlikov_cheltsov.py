from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_wave85_iskovskikh_manin():
    res_list = client.get("/api/iskovskikh-manin/quartics")
    assert res_list.status_code == 200
    assert res_list.json()["capability"] == "275"

    res_eval = client.post("/api/iskovskikh-manin/evaluate-rigidity", json={"quartic_id": "im-quartic-threefold-p4"})
    assert res_eval.status_code == 200
    assert res_eval.json()["status"] == "ISKOVSKIKH_MANIN_LOCKED"


def test_wave85_iskovskikh_manin_metrics():
    res = client.get("/api/iskovskikh-manin/metrics")
    assert res.status_code == 200
    assert res.json()["status"] == "ISKOVSKIKH_MANIN_ACTIVE"


def test_wave85_pukhlikov_rigidity():
    res_list = client.get("/api/pukhlikov-rigidity/hypersurfaces")
    assert res_list.status_code == 200
    assert res_list.json()["capability"] == "276"

    res_eval = client.post("/api/pukhlikov-rigidity/evaluate-superrigidity", json={"hypersurface_id": "pukhlikov-fano-v-n-pn"})
    assert res_eval.status_code == 200
    assert res_eval.json()["status"] == "PUKHLIKOV_SUPERRIGID_LOCKED"


def test_wave85_pukhlikov_rigidity_metrics():
    res = client.get("/api/pukhlikov-rigidity/metrics")
    assert res.status_code == 200
    assert res.json()["status"] == "PUKHLIKOV_SUPERRIGID_ACTIVE"


def test_wave85_cheltsov_alpha():
    res_list = client.get("/api/cheltsov-alpha/invariants")
    assert res_list.status_code == 200
    assert res_list.json()["capability"] == "277"

    res_eval = client.post("/api/cheltsov-alpha/evaluate-alpha", json={"invariant_id": "cheltsov-tian-alpha-3fold"})
    assert res_eval.status_code == 200
    assert res_eval.json()["status"] == "CHELTSOV_ALPHA_LOCKED"


def test_wave85_cheltsov_alpha_metrics():
    res = client.get("/api/cheltsov-alpha/metrics")
    assert res.status_code == 200
    assert res.json()["status"] == "CHELTSOV_ALPHA_ACTIVE"


def test_wave85_supercritical_brine_supergrid():
    res_list = client.get("/api/planetary-supercritical-brine/wells")
    assert res_list.status_code == 200
    assert res_list.json()["nominal_baseload_gw"] == 12.6

    res_harvest = client.post("/api/planetary-supercritical-brine/harvest-supercritical-brine-power", json={"enthalpy_gain": 1.04})
    assert res_harvest.status_code == 200
    assert res_harvest.json()["status"] == "SUPERCRITICAL_BRINE_POWER_DISPATCHED"


def test_wave85_supercritical_brine_metrics():
    res = client.get("/api/planetary-supercritical-brine/metrics")
    assert res.status_code == 200
    assert res.json()["status"] == "SUPERCRITICAL_BRINE_SUPERGRID_ACTIVE"


def test_wave85_health_version():
    res = client.get("/health")
    assert res.status_code == 200
    assert res.json()["version"] == "12.5.0"
