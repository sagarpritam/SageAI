from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_wave78_chiral_de_rham_sheaves_and_evaluate():
    res_list = client.get("/api/chiral-de-rham/sheaves")
    assert res_list.status_code == 200
    assert res_list.json()["capability"] == "254"

    res_eval = client.post("/api/chiral-de-rham/evaluate-chiral-de-rham", json={"sheaf_id": "cdr-calabi-yau-cy3"})
    assert res_eval.status_code == 200
    assert res_eval.json()["status"] == "CHIRAL_DE_RHAM_LOCKED"


def test_wave78_chiral_de_rham_metrics():
    res = client.get("/api/chiral-de-rham/metrics")
    assert res.status_code == 200
    assert res.json()["status"] == "CHIRAL_DE_RHAM_ACTIVE"


def test_wave78_bd_chiral_operad_and_evaluate():
    res_list = client.get("/api/bd-chiral-operad/operads")
    assert res_list.status_code == 200
    assert res_list.json()["capability"] == "255"

    res_eval = client.post("/api/bd-chiral-operad/evaluate-bd-operad", json={"operad_id": "bd-ran-space-factorization"})
    assert res_eval.status_code == 200
    assert res_eval.json()["status"] == "BD_CHIRAL_OPERAD_LOCKED"


def test_wave78_bd_chiral_operad_metrics():
    res = client.get("/api/bd-chiral-operad/metrics")
    assert res.status_code == 200
    assert res.json()["status"] == "BD_CHIRAL_OPERAD_ACTIVE"


def test_wave78_costello_bv_renorm_and_evaluate():
    res_list = client.get("/api/costello-bv-renorm/flows")
    assert res_list.status_code == 200
    assert res_list.json()["capability"] == "256"

    res_eval = client.post("/api/costello-bv-renorm/evaluate-bv-renorm", json={"flow_id": "costello-bv-ym-4d"})
    assert res_eval.status_code == 200
    assert res_eval.json()["status"] == "COSTELLO_BV_RENORM_LOCKED"


def test_wave78_costello_bv_renorm_metrics():
    res = client.get("/api/costello-bv-renorm/metrics")
    assert res.status_code == 200
    assert res.json()["status"] == "COSTELLO_BV_RENORM_ACTIVE"


def test_wave78_polar_wind_arrays_and_harvest():
    res_list = client.get("/api/planetary-polar-wind/arrays")
    assert res_list.status_code == 200
    assert res_list.json()["nominal_baseload_gw"] == 12.04

    res_harvest = client.post("/api/planetary-polar-wind/harvest-polar-wind-power", json={"ambipolar_gain": 1.04})
    assert res_harvest.status_code == 200
    assert res_harvest.json()["status"] == "POLAR_WIND_POWER_DISPATCHED"


def test_wave78_polar_wind_metrics():
    res = client.get("/api/planetary-polar-wind/metrics")
    assert res.status_code == 200
    assert res.json()["status"] == "POLAR_WIND_SUPERGRID_ACTIVE"


def test_wave78_health_version():
    res = client.get("/health")
    assert res.status_code == 200
    assert res.json()["version"] == "11.8.0"
