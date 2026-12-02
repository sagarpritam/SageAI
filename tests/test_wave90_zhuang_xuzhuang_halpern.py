from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_wave90_zhuang_destabilization():
    res_list = client.get("/api/zhuang-destabilization/valuations")
    assert res_list.status_code == 200
    assert res_list.json()["capability"] == "290"

    res_eval = client.post(
        "/api/zhuang-destabilization/evaluate-destabilization",
        json={"valuation_id": "zhuang-equivariant-delta"},
    )
    assert res_eval.status_code == 200
    assert res_eval.json()["status"] == "ZHUANG_DESTABILIZATION_LOCKED"


def test_wave90_zhuang_destabilization_metrics():
    res = client.get("/api/zhuang-destabilization/metrics")
    assert res.status_code == 200
    assert res.json()["status"] == "ZHUANG_DESTABILIZATION_ACTIVE"


def test_wave90_xu_zhuang_fg():
    res_list = client.get("/api/xu-zhuang-fg/rings")
    assert res_list.status_code == 200
    assert res_list.json()["capability"] == "291"

    res_eval = client.post(
        "/api/xu-zhuang-fg/evaluate-fg", json={"ring_id": "xz-graded-ring-gr-v"}
    )
    assert res_eval.status_code == 200
    assert res_eval.json()["status"] == "XU_ZHUANG_FG_LOCKED"


def test_wave90_xu_zhuang_fg_metrics():
    res = client.get("/api/xu-zhuang-fg/metrics")
    assert res.status_code == 200
    assert res.json()["status"] == "XU_ZHUANG_FG_ACTIVE"


def test_wave90_halpern_leistner():
    res_list = client.get("/api/halpern-leistner/strata")
    assert res_list.status_code == 200
    assert res_list.json()["capability"] == "292"

    res_eval = client.post(
        "/api/halpern-leistner/evaluate-theta",
        json={"stratum_id": "hl-theta-stratification"},
    )
    assert res_eval.status_code == 200
    assert res_eval.json()["status"] == "HALPERN_LEISTNER_LOCKED"


def test_wave90_halpern_leistner_metrics():
    res = client.get("/api/halpern-leistner/metrics")
    assert res.status_code == 200
    assert res.json()["status"] == "HALPERN_LEISTNER_ACTIVE"


def test_wave90_plasmasheet_supergrid():
    res_list = client.get("/api/planetary-plasmasheet/nodes")
    assert res_list.status_code == 200
    assert res_list.json()["nominal_baseload_gw"] == 13.0

    res_harvest = client.post(
        "/api/planetary-plasmasheet/harvest-plasmasheet-power",
        json={"reconnection_gain": 1.04},
    )
    assert res_harvest.status_code == 200
    assert res_harvest.json()["status"] == "PLASMASHEET_POWER_DISPATCHED"


def test_wave90_plasmasheet_metrics():
    res = client.get("/api/planetary-plasmasheet/metrics")
    assert res.status_code == 200
    assert res.json()["status"] == "PLASMASHEET_SUPERGRID_ACTIVE"


def test_wave90_health_version():
    res = client.get("/health")
    assert res.status_code == 200
    major = int(res.json()["version"].split(".")[0])
    assert major >= 13
