from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_wave81_kontsevich_manin_gw():
    res_list = client.get("/api/kontsevich-manin/axioms")
    assert res_list.status_code == 200
    assert res_list.json()["capability"] == "263"

    res_eval = client.post("/api/kontsevich-manin/evaluate-km-gw", json={"axiom_id": "km-splitting-axiom"})
    assert res_eval.status_code == 200
    assert res_eval.json()["status"] == "KONTSEVICH_MANIN_GW_LOCKED"


def test_wave81_kontsevich_manin_metrics():
    res = client.get("/api/kontsevich-manin/metrics")
    assert res.status_code == 200
    assert res.json()["status"] == "KONTSEVICH_MANIN_GW_ACTIVE"


def test_wave81_behrend_fantechi():
    res_list = client.get("/api/behrend-fantechi/cones")
    assert res_list.status_code == 200
    assert res_list.json()["capability"] == "264"

    res_eval = client.post("/api/behrend-fantechi/evaluate-virtual-cycle", json={"cone_id": "bf-perfect-obstruction-theory"})
    assert res_eval.status_code == 200
    assert res_eval.json()["status"] == "BEHREND_FANTECHI_LOCKED"


def test_wave81_behrend_fantechi_metrics():
    res = client.get("/api/behrend-fantechi/metrics")
    assert res.status_code == 200
    assert res.json()["status"] == "BEHREND_FANTECHI_ACTIVE"


def test_wave81_graber_pandharipande():
    res_list = client.get("/api/graber-pandharipande/loci")
    assert res_list.status_code == 200
    assert res_list.json()["capability"] == "265"

    res_eval = client.post("/api/graber-pandharipande/evaluate-localization", json={"locus_id": "gp-torus-fixed-locus"})
    assert res_eval.status_code == 200
    assert res_eval.json()["status"] == "GRABER_PANDHARIPANDE_LOCKED"


def test_wave81_graber_pandharipande_metrics():
    res = client.get("/api/graber-pandharipande/metrics")
    assert res.status_code == 200
    assert res.json()["status"] == "GRABER_PANDHARIPANDE_ACTIVE"


def test_wave81_cmb_coupling_supergrid():
    res_list = client.get("/api/planetary-cmb-coupling/couplers")
    assert res_list.status_code == 200
    assert res_list.json()["nominal_baseload_gw"] == 12.28

    res_harvest = client.post("/api/planetary-cmb-coupling/harvest-cmb-power", json={"torque_gain": 1.04})
    assert res_harvest.status_code == 200
    assert res_harvest.json()["status"] == "CMB_COUPLING_POWER_DISPATCHED"


def test_wave81_cmb_coupling_metrics():
    res = client.get("/api/planetary-cmb-coupling/metrics")
    assert res.status_code == 200
    assert res.json()["status"] == "CMB_COUPLING_SUPERGRID_ACTIVE"


def test_wave81_health_version():
    res = client.get("/health")
    assert res.status_code == 200
    assert res.json()["version"] == "12.1.0"
