from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_wave87_chen_donaldson_sun():
    res_list = client.get("/api/chen-donaldson-sun/ke-metrics")
    assert res_list.status_code == 200
    assert res_list.json()["capability"] == "281"

    res_eval = client.post("/api/chen-donaldson-sun/evaluate-cds", json={"metric_id": "cds-ytd-conjecture-ke"})
    assert res_eval.status_code == 200
    assert res_eval.json()["status"] == "CHEN_DONALDSON_SUN_LOCKED"


def test_wave87_chen_donaldson_sun_metrics():
    res = client.get("/api/chen-donaldson-sun/metrics")
    assert res.status_code == 200
    assert res.json()["status"] == "CHEN_DONALDSON_SUN_ACTIVE"


def test_wave87_tian_mabuchi():
    res_list = client.get("/api/tian-mabuchi/functionals")
    assert res_list.status_code == 200
    assert res_list.json()["capability"] == "282"

    res_eval = client.post("/api/tian-mabuchi/evaluate-k-energy", json={"functional_id": "tm-mabuchi-k-energy"})
    assert res_eval.status_code == 200
    assert res_eval.json()["status"] == "TIAN_MABUCHI_LOCKED"


def test_wave87_tian_mabuchi_metrics():
    res = client.get("/api/tian-mabuchi/metrics")
    assert res.status_code == 200
    assert res.json()["status"] == "TIAN_MABUCHI_ACTIVE"


def test_wave87_bbj_variational():
    res_list = client.get("/api/bbj-variational/potentials")
    assert res_list.status_code == 200
    assert res_list.json()["capability"] == "283"

    res_eval = client.post("/api/bbj-variational/evaluate-bbj", json={"potential_id": "bbj-berkovich-na-mabuchi"})
    assert res_eval.status_code == 200
    assert res_eval.json()["status"] == "BBJ_VARIATIONAL_LOCKED"


def test_wave87_bbj_variational_metrics():
    res = client.get("/api/bbj-variational/metrics")
    assert res.status_code == 200
    assert res.json()["status"] == "BBJ_VARIATIONAL_ACTIVE"


def test_wave87_noctilucent_ice_supergrid():
    res_list = client.get("/api/planetary-noctilucent-ice/capacitors")
    assert res_list.status_code == 200
    assert res_list.json()["nominal_baseload_gw"] == 12.76

    res_harvest = client.post("/api/planetary-noctilucent-ice/harvest-noctilucent-power", json={"dielectric_gain": 1.04})
    assert res_harvest.status_code == 200
    assert res_harvest.json()["status"] == "NOCTILUCENT_ICE_POWER_DISPATCHED"


def test_wave87_noctilucent_ice_metrics():
    res = client.get("/api/planetary-noctilucent-ice/metrics")
    assert res.status_code == 200
    assert res.json()["status"] == "NOCTILUCENT_ICE_SUPERGRID_ACTIVE"


def test_wave87_health_version():
    res = client.get("/health")
    assert res.status_code == 200
    assert res.json()["version"] == "12.7.0"
