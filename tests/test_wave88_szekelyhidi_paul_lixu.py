from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_wave88_szekelyhidi_calabi():
    res_list = client.get("/api/szekelyhidi-calabi/flows")
    assert res_list.status_code == 200
    assert res_list.json()["capability"] == "284"

    res_eval = client.post("/api/szekelyhidi-calabi/evaluate-calabi-flow", json={"flow_id": "sc-calabi-flow-cscK"})
    assert res_eval.status_code == 200
    assert res_eval.json()["status"] == "SZEKELYHIDI_CALABI_LOCKED"


def test_wave88_szekelyhidi_calabi_metrics():
    res = client.get("/api/szekelyhidi-calabi/metrics")
    assert res.status_code == 200
    assert res.json()["status"] == "SZEKELYHIDI_CALABI_ACTIVE"


def test_wave88_paul_tian_cm():
    res_list = client.get("/api/paul-tian-cm/discriminants")
    assert res_list.status_code == 200
    assert res_list.json()["capability"] == "285"

    res_eval = client.post("/api/paul-tian-cm/evaluate-cm-stability", json={"discriminant_id": "pt-cm-hyperdiscriminant"})
    assert res_eval.status_code == 200
    assert res_eval.json()["status"] == "PAUL_TIAN_CM_LOCKED"


def test_wave88_paul_tian_cm_metrics():
    res = client.get("/api/paul-tian-cm/metrics")
    assert res.status_code == 200
    assert res.json()["status"] == "PAUL_TIAN_CM_ACTIVE"


def test_wave88_li_xu_volume():
    res_list = client.get("/api/li-xu-volume/cones")
    assert res_list.status_code == 200
    assert res_list.json()["capability"] == "286"

    res_eval = client.post("/api/li-xu-volume/evaluate-volume", json={"cone_id": "lx-normalized-volume-klt"})
    assert res_eval.status_code == 200
    assert res_eval.json()["status"] == "LI_XU_VOLUME_LOCKED"


def test_wave88_li_xu_volume_metrics():
    res = client.get("/api/li-xu-volume/metrics")
    assert res.status_code == 200
    assert res.json()["status"] == "LI_XU_VOLUME_ACTIVE"


def test_wave88_thermospheric_tidal_supergrid():
    res_list = client.get("/api/planetary-thermospheric-tidal/dynamos")
    assert res_list.status_code == 200
    assert res_list.json()["nominal_baseload_gw"] == 12.84

    res_harvest = client.post("/api/planetary-thermospheric-tidal/harvest-thermospheric-tidal-power", json={"tidal_gain": 1.04})
    assert res_harvest.status_code == 200
    assert res_harvest.json()["status"] == "THERMOSPHERIC_TIDAL_POWER_DISPATCHED"


def test_wave88_thermospheric_tidal_metrics():
    res = client.get("/api/planetary-thermospheric-tidal/metrics")
    assert res.status_code == 200
    assert res.json()["status"] == "THERMOSPHERIC_TIDAL_SUPERGRID_ACTIVE"


def test_wave88_health_version():
    res = client.get("/health")
    assert res.status_code == 200
    assert res.json()["version"] == "12.8.0"
