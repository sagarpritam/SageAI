from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_wave79_kapustin_orlov_b_model():
    res_list = client.get("/api/kapustin-orlov/factorizations")
    assert res_list.status_code == 200
    assert res_list.json()["capability"] == "257"

    res_eval = client.post("/api/kapustin-orlov/evaluate-b-model", json={"factorization_id": "ko-lg-quintic-w"})
    assert res_eval.status_code == 200
    assert res_eval.json()["status"] == "KAPUSTIN_ORLOV_B_MODEL_LOCKED"


def test_wave79_kapustin_orlov_metrics():
    res = client.get("/api/kapustin-orlov/metrics")
    assert res.status_code == 200
    assert res.json()["status"] == "KAPUSTIN_ORLOV_B_MODEL_ACTIVE"


def test_wave79_teleman_cohft():
    res_list = client.get("/api/teleman-cohft/cohfts")
    assert res_list.status_code == 200
    assert res_list.json()["capability"] == "258"

    res_eval = client.post("/api/teleman-cohft/evaluate-cohft", json={"cohft_id": "teleman-semisimple-quantum-k"})
    assert res_eval.status_code == 200
    assert res_eval.json()["status"] == "TELEMAN_COHFT_LOCKED"


def test_wave79_teleman_cohft_metrics():
    res = client.get("/api/teleman-cohft/metrics")
    assert res.status_code == 200
    assert res.json()["status"] == "TELEMAN_COHFT_ACTIVE"


def test_wave79_givental_r_matrix():
    res_list = client.get("/api/givental-r-matrix/operators")
    assert res_list.status_code == 200
    assert res_list.json()["capability"] == "259"

    res_eval = client.post("/api/givental-r-matrix/evaluate-r-matrix", json={"operator_id": "givental-symplectic-loop-r"})
    assert res_eval.status_code == 200
    assert res_eval.json()["status"] == "GIVENTAL_R_MATRIX_LOCKED"


def test_wave79_givental_r_matrix_metrics():
    res = client.get("/api/givental-r-matrix/metrics")
    assert res.status_code == 200
    assert res.json()["status"] == "GIVENTAL_R_MATRIX_ACTIVE"


def test_wave79_iar_supergrid():
    res_list = client.get("/api/planetary-iar/resonators")
    assert res_list.status_code == 200
    assert res_list.json()["nominal_baseload_gw"] == 12.12

    res_harvest = client.post("/api/planetary-iar/harvest-iar-power", json={"q_factor_gain": 1.04})
    assert res_harvest.status_code == 200
    assert res_harvest.json()["status"] == "IAR_POWER_DISPATCHED"


def test_wave79_iar_metrics():
    res = client.get("/api/planetary-iar/metrics")
    assert res.status_code == 200
    assert res.json()["status"] == "IAR_SUPERGRID_ACTIVE"


def test_wave79_health_version():
    res = client.get("/health")
    assert res.status_code == 200
    assert res.json()["version"] == "11.9.0"
