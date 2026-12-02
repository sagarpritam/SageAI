from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_mori_bend_routes():
    assert client.get("/api/mori-bend/rays").status_code == 200
    res = client.post(
        "/api/mori-bend/evaluate-bend", json={"ray_id": "t-mori", "dimension": 4}
    )
    assert res.status_code == 200
    assert res.json()["rational_curve_exists"] is True
    assert client.get("/api/mori-bend/metrics").status_code == 200


def test_reid_pagoda_routes():
    assert client.get("/api/reid-pagoda/flops").status_code == 200
    res = client.post(
        "/api/reid-pagoda/evaluate-flop",
        json={"flop_id": "t-pagoda", "width_k": 3, "terminal_index": 1},
    )
    assert res.status_code == 200
    assert res.json()["flop_resolved"] is True
    assert client.get("/api/reid-pagoda/metrics").status_code == 200


def test_corti_rigidity_routes():
    assert client.get("/api/corti-rigidity/varieties").status_code == 200
    res = client.post(
        "/api/corti-rigidity/evaluate-rigidity",
        json={"variety_id": "t-corti", "dimension": 4, "noether_fano_satisfied": True},
    )
    assert res.status_code == 200
    assert res.json()["birationally_rigid"] is True
    assert client.get("/api/corti-rigidity/metrics").status_code == 200


def test_planetary_foreshock_routes():
    assert client.get("/api/planetary-foreshock/nodes").status_code == 200
    res = client.post(
        "/api/planetary-foreshock/harvest-whistler-power",
        json={"node_id": "foreshock-whistler-02", "frequency_hz": 1.2},
    )
    assert res.status_code == 200
    assert res.json()["nominal_baseload_gw"] == 13.300
    assert client.get("/api/planetary-foreshock/metrics").status_code == 200
