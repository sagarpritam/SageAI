from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_wave86_fujita_odaka():
    res_list = client.get("/api/fujita-odaka/valuations")
    assert res_list.status_code == 200
    assert res_list.json()["capability"] == "278"

    res_eval = client.post("/api/fujita-odaka/evaluate-delta", json={"valuation_id": "fo-delta-divisorial-val"})
    assert res_eval.status_code == 200
    assert res_eval.json()["status"] == "FUJITA_ODAKA_DELTA_LOCKED"


def test_wave86_fujita_odaka_metrics():
    res = client.get("/api/fujita-odaka/metrics")
    assert res.status_code == 200
    assert res.json()["status"] == "FUJITA_ODAKA_DELTA_ACTIVE"


def test_wave86_blum_liu_xu():
    res_list = client.get("/api/blum-liu-xu/stacks")
    assert res_list.status_code == 200
    assert res_list.json()["capability"] == "279"

    res_eval = client.post("/api/blum-liu-xu/evaluate-k-moduli", json={"stack_id": "blx-k-moduli-proper"})
    assert res_eval.status_code == 200
    assert res_eval.json()["status"] == "BLUM_LIU_XU_LOCKED"


def test_wave86_blum_liu_xu_metrics():
    res = client.get("/api/blum-liu-xu/metrics")
    assert res.status_code == 200
    assert res.json()["status"] == "BLUM_LIU_XU_ACTIVE"


def test_wave86_donaldson_futaki():
    res_list = client.get("/api/donaldson-futaki/configs")
    assert res_list.status_code == 200
    assert res_list.json()["capability"] == "280"

    res_eval = client.post("/api/donaldson-futaki/evaluate-df", json={"config_id": "df-test-config-positive"})
    assert res_eval.status_code == 200
    assert res_eval.json()["status"] == "DONALDSON_FUTAKI_LOCKED"


def test_wave86_donaldson_futaki_metrics():
    res = client.get("/api/donaldson-futaki/metrics")
    assert res.status_code == 200
    assert res.json()["status"] == "DONALDSON_FUTAKI_ACTIVE"


def test_wave86_jetstream_kite_supergrid():
    res_list = client.get("/api/planetary-jetstream-kite/kites")
    assert res_list.status_code == 200
    assert res_list.json()["nominal_baseload_gw"] == 12.68

    res_harvest = client.post("/api/planetary-jetstream-kite/harvest-jetstream-kite-power", json={"aero_gain": 1.04})
    assert res_harvest.status_code == 200
    assert res_harvest.json()["status"] == "JETSTREAM_KITE_POWER_DISPATCHED"


def test_wave86_jetstream_kite_metrics():
    res = client.get("/api/planetary-jetstream-kite/metrics")
    assert res.status_code == 200
    assert res.json()["status"] == "JETSTREAM_KITE_SUPERGRID_ACTIVE"


def test_wave86_health_version():
    res = client.get("/health")
    assert res.status_code == 200
    assert res.json()["version"] == "12.6.0"
