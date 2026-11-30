from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_wave89_hein_sun():
    res_list = client.get("/api/hein-sun/cones")
    assert res_list.status_code == 200
    assert res_list.json()["capability"] == "287"

    res_eval = client.post("/api/hein-sun/evaluate-tangent-cone", json={"cone_id": "hs-two-step-tangent"})
    assert res_eval.status_code == 200
    assert res_eval.json()["status"] == "HEIN_SUN_TANGENT_LOCKED"


def test_wave89_hein_sun_metrics():
    res = client.get("/api/hein-sun/metrics")
    assert res.status_code == 200
    assert res.json()["status"] == "HEIN_SUN_TANGENT_ACTIVE"


def test_wave89_liu_xu_cubic():
    res_list = client.get("/api/liu-xu-cubic/fourfolds")
    assert res_list.status_code == 200
    assert res_list.json()["capability"] == "288"

    res_eval = client.post("/api/liu-xu-cubic/evaluate-cubic", json={"fourfold_id": "lx-cubic-fourfold-p5"})
    assert res_eval.status_code == 200
    assert res_eval.json()["status"] == "LIU_XU_CUBIC_LOCKED"


def test_wave89_liu_xu_cubic_metrics():
    res = client.get("/api/liu-xu-cubic/metrics")
    assert res.status_code == 200
    assert res.json()["status"] == "LIU_XU_CUBIC_ACTIVE"


def test_wave89_abbasi_fano():
    res_list = client.get("/api/abbasi-fano/strata")
    assert res_list.status_code == 200
    assert res_list.json()["capability"] == "289"

    res_eval = client.post("/api/abbasi-fano/evaluate-stratum", json={"stratum_id": "akx-fano-k-poly"})
    assert res_eval.status_code == 200
    assert res_eval.json()["status"] == "ABBASI_FANO_LOCKED"


def test_wave89_abbasi_fano_metrics():
    res = client.get("/api/abbasi-fano/metrics")
    assert res.status_code == 200
    assert res.json()["status"] == "ABBASI_FANO_ACTIVE"


def test_wave89_lyman_alpha_supergrid():
    res_list = client.get("/api/planetary-lyman-alpha/collectors")
    assert res_list.status_code == 200
    assert res_list.json()["nominal_baseload_gw"] == 12.92

    res_harvest = client.post("/api/planetary-lyman-alpha/harvest-lyman-alpha-power", json={"uv_gain": 1.04})
    assert res_harvest.status_code == 200
    assert res_harvest.json()["status"] == "LYMAN_ALPHA_POWER_DISPATCHED"


def test_wave89_lyman_alpha_metrics():
    res = client.get("/api/planetary-lyman-alpha/metrics")
    assert res.status_code == 200
    assert res.json()["status"] == "LYMAN_ALPHA_SUPERGRID_ACTIVE"


def test_wave89_health_version():
    res = client.get("/health")
    assert res.status_code == 200
    assert res.json()["version"] == "12.9.0"
