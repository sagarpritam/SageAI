from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_wave84_mori_bend_break():
    res_list = client.get("/api/mori-bend-break/curves")
    assert res_list.status_code == 200
    assert res_list.json()["capability"] == "272"

    res_eval = client.post("/api/mori-bend-break/evaluate-bend-break", json={"curve_id": "mori-bend-break-char-p"})
    assert res_eval.status_code == 200
    assert res_eval.json()["status"] == "MORI_BEND_BREAK_LOCKED"


def test_wave84_mori_bend_break_metrics():
    res = client.get("/api/mori-bend-break/metrics")
    assert res.status_code == 200
    assert res.json()["status"] == "MORI_BEND_BREAK_ACTIVE"


def test_wave84_campana_rc():
    res_list = client.get("/api/campana-rc/varieties")
    assert res_list.status_code == 200
    assert res_list.json()["capability"] == "273"

    res_eval = client.post("/api/campana-rc/evaluate-rc", json={"variety_id": "campana-kmm-rc-fibration"})
    assert res_eval.status_code == 200
    assert res_eval.json()["status"] == "CAMPANA_RC_LOCKED"


def test_wave84_campana_rc_metrics():
    res = client.get("/api/campana-rc/metrics")
    assert res.status_code == 200
    assert res.json()["status"] == "CAMPANA_RC_ACTIVE"


def test_wave84_debarre_fano():
    res_list = client.get("/api/debarre-fano/fanos")
    assert res_list.status_code == 200
    assert res_list.json()["capability"] == "274"

    res_eval = client.post("/api/debarre-fano/evaluate-fano", json={"fano_id": "debarre-fano-index-n"})
    assert res_eval.status_code == 200
    assert res_eval.json()["status"] == "DEBARRE_FANO_LOCKED"


def test_wave84_debarre_fano_metrics():
    res = client.get("/api/debarre-fano/metrics")
    assert res.status_code == 200
    assert res.json()["status"] == "DEBARRE_FANO_ACTIVE"


def test_wave84_abyssal_salinity_supergrid():
    res_list = client.get("/api/planetary-abyssal-salinity/cells")
    assert res_list.status_code == 200
    assert res_list.json()["nominal_baseload_gw"] == 12.52

    res_harvest = client.post("/api/planetary-abyssal-salinity/harvest-abyssal-salinity-power", json={"osmotic_gain": 1.04})
    assert res_harvest.status_code == 200
    assert res_harvest.json()["status"] == "ABYSSAL_SALINITY_POWER_DISPATCHED"


def test_wave84_abyssal_salinity_metrics():
    res = client.get("/api/planetary-abyssal-salinity/metrics")
    assert res.status_code == 200
    assert res.json()["status"] == "ABYSSAL_SALINITY_SUPERGRID_ACTIVE"


def test_wave84_health_version():
    res = client.get("/health")
    assert res.status_code == 200
    assert res.json()["version"] == "12.4.0"
