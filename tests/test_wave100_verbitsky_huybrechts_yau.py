from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_verbitsky_torelli_routes():
    assert client.get("/api/verbitsky-torelli/manifolds").status_code == 200
    res = client.post(
        "/api/verbitsky-torelli/evaluate-torelli",
        json={"manifold_id": "t-vt", "teichmuller_component": "Teich_bir_0"},
    )
    assert res.status_code == 200
    assert res.json()["global_torelli_holds"] is True
    assert client.get("/api/verbitsky-torelli/metrics").status_code == 200


def test_huybrechts_mukai_routes():
    assert client.get("/api/huybrechts-mukai/surfaces").status_code == 200
    res = client.post(
        "/api/huybrechts-mukai/evaluate-mukai", json={"surface_id": "t-hm", "rank": 24}
    )
    assert res.status_code == 200
    assert res.json()["hodge_isometry"] is True
    assert client.get("/api/huybrechts-mukai/metrics").status_code == 200


def test_yau_calabi_routes():
    assert client.get("/api/yau-calabi/manifolds").status_code == 200
    res = client.post(
        "/api/yau-calabi/evaluate-metric",
        json={"manifold_id": "t-cy", "c1_vanishes": True},
    )
    assert res.status_code == 200
    assert res.json()["ricci_flat_metric"] is True
    assert client.get("/api/yau-calabi/metrics").status_code == 200


def test_planetary_oort_lens_routes():
    assert client.get("/api/planetary-oort-lens/nodes").status_code == 200
    res = client.post(
        "/api/planetary-oort-lens/harvest-sgl-power",
        json={"node_id": "sgl-focal-550au-01", "focal_au": 600.0},
    )
    assert res.status_code == 200
    assert res.json()["nominal_baseload_gw"] == 14.000
    assert client.get("/api/planetary-oort-lens/metrics").status_code == 200
