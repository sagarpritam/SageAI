from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_birkar_bab_routes():
    assert client.get("/api/birkar-bab/families").status_code == 200
    res = client.post(
        "/api/birkar-bab/evaluate-bab",
        json={"family_id": "t-fano", "epsilon_lc": 0.2, "dimension": 3},
    )
    assert res.status_code == 200
    assert res.json()["bounded"] is True
    assert client.get("/api/birkar-bab/metrics").status_code == 200


def test_hmx_acc_routes():
    assert client.get("/api/hmx-acc/chains").status_code == 200
    res = client.post(
        "/api/hmx-acc/evaluate-acc",
        json={"chain_id": "t-lct", "dimension": 4, "lct_value": 0.6},
    )
    assert res.status_code == 200
    assert res.json()["acc_satisfied"] is True
    assert client.get("/api/hmx-acc/metrics").status_code == 200


def test_bchm_mmp_routes():
    assert client.get("/api/bchm-mmp/runs").status_code == 200
    res = client.post(
        "/api/bchm-mmp/evaluate-mmp",
        json={"run_id": "t-mmp", "pair_type": "klt_general_type", "flips_count": 5},
    )
    assert res.status_code == 200
    assert res.json()["canonical_ring_fg"] is True
    assert client.get("/api/bchm-mmp/metrics").status_code == 200


def test_planetary_magnetosheath_routes():
    assert client.get("/api/planetary-magnetosheath/nodes").status_code == 200
    res = client.post(
        "/api/planetary-magnetosheath/harvest-cascade-power",
        json={"node_id": "sheath-subsolar-01", "alfvenic_mach": 6.0},
    )
    assert res.status_code == 200
    assert res.json()["nominal_baseload_gw"] == 13.100
    assert client.get("/api/planetary-magnetosheath/metrics").status_code == 200
