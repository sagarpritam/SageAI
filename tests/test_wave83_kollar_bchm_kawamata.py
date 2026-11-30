from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_wave83_kollar_mori():
    res_list = client.get("/api/kollar-mori/contractions")
    assert res_list.status_code == 200
    assert res_list.json()["capability"] == "269"

    res_eval = client.post("/api/kollar-mori/evaluate-mmp", json={"contraction_id": "km-mmp-extremal-ray"})
    assert res_eval.status_code == 200
    assert res_eval.json()["status"] == "KOLLAR_MORI_MMP_LOCKED"


def test_wave83_kollar_mori_metrics():
    res = client.get("/api/kollar-mori/metrics")
    assert res.status_code == 200
    assert res.json()["status"] == "KOLLAR_MORI_MMP_ACTIVE"


def test_wave83_bchm():
    res_list = client.get("/api/bchm-mmp/rings")
    assert res_list.status_code == 200
    assert res_list.json()["capability"] == "270"

    res_eval = client.post("/api/bchm-mmp/evaluate-bchm", json={"ring_id": "bchm-canonical-ring-r-x"})
    assert res_eval.status_code == 200
    assert res_eval.json()["status"] == "BCHM_FINITE_GEN_LOCKED"


def test_wave83_bchm_metrics():
    res = client.get("/api/bchm-mmp/metrics")
    assert res.status_code == 200
    assert res.json()["status"] == "BCHM_FINITE_GEN_ACTIVE"


def test_wave83_kawamata_klt():
    res_list = client.get("/api/kawamata-klt/pairs")
    assert res_list.status_code == 200
    assert res_list.json()["capability"] == "271"

    res_eval = client.post("/api/kawamata-klt/evaluate-klt", json={"pair_id": "kawamata-klt-pair"})
    assert res_eval.status_code == 200
    assert res_eval.json()["status"] == "KAWAMATA_KLT_LOCKED"


def test_wave83_kawamata_klt_metrics():
    res = client.get("/api/kawamata-klt/metrics")
    assert res.status_code == 200
    assert res.json()["status"] == "KAWAMATA_KLT_ACTIVE"


def test_wave83_litho_piezo_supergrid():
    res_list = client.get("/api/planetary-litho-piezo/arrays")
    assert res_list.status_code == 200
    assert res_list.json()["nominal_baseload_gw"] == 12.44

    res_harvest = client.post("/api/planetary-litho-piezo/harvest-litho-piezo-power", json={"strain_gain": 1.04})
    assert res_harvest.status_code == 200
    assert res_harvest.json()["status"] == "LITHO_PIEZO_POWER_DISPATCHED"


def test_wave83_litho_piezo_metrics():
    res = client.get("/api/planetary-litho-piezo/metrics")
    assert res.status_code == 200
    assert res.json()["status"] == "LITHO_PIEZO_SUPERGRID_ACTIVE"


def test_wave83_health_version():
    res = client.get("/health")
    assert res.status_code == 200
    assert res.json()["version"] == "12.3.0"
