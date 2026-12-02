from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_schreieder_torsion_routes():
    assert client.get("/api/schreieder-torsion/bundles").status_code == 200
    res = client.post(
        "/api/schreieder-torsion/evaluate-torsion",
        json={"bundle_id": "t-schreieder", "dimension": 4, "degree": 9},
    )
    assert res.status_code == 200
    assert res.json()["stably_non_rational"] is True
    assert client.get("/api/schreieder-torsion/metrics").status_code == 200


def test_kt_specialization_routes():
    assert client.get("/api/kt-specialization/varieties").status_code == 200
    res = client.post(
        "/api/kt-specialization/evaluate-specialization",
        json={"variety_id": "t-kt", "burnside_invariant": "Burn_4(k)"},
    )
    assert res.status_code == 200
    assert res.json()["specialization_closed"] is True
    assert client.get("/api/kt-specialization/metrics").status_code == 200


def test_nicaise_shinder_routes():
    assert client.get("/api/nicaise-shinder/degenerations").status_code == 200
    res = client.post(
        "/api/nicaise-shinder/evaluate-volume",
        json={"degeneration_id": "t-ns", "tropical_dim": 4},
    )
    assert res.status_code == 200
    assert res.json()["motivic_obstruction"] is True
    assert client.get("/api/nicaise-shinder/metrics").status_code == 200


def test_planetary_bowwave_routes():
    assert client.get("/api/planetary-bowwave/nodes").status_code == 200
    res = client.post(
        "/api/planetary-bowwave/harvest-bowwave-power",
        json={"node_id": "bowwave-lism-apex-01", "draping_nt": 0.48},
    )
    assert res.status_code == 200
    assert res.json()["nominal_baseload_gw"] == 13.600
    assert client.get("/api/planetary-bowwave/metrics").status_code == 200
