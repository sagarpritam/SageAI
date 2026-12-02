from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_artin_mumford_routes():
    assert client.get("/api/artin-mumford/bundles").status_code == 200
    res = client.post(
        "/api/artin-mumford/evaluate-torsion",
        json={"bundle_id": "t-am", "torsion_order": 2},
    )
    assert res.status_code == 200
    assert res.json()["non_rational_unirational"] is True
    assert client.get("/api/artin-mumford/metrics").status_code == 200


def test_voisin_ch0_routes():
    assert client.get("/api/voisin-ch0/varieties").status_code == 200
    res = client.post(
        "/api/voisin-ch0/evaluate-ch0",
        json={"variety_id": "t-voisin", "dimension": 4, "ch0_trivial": False},
    )
    assert res.status_code == 200
    assert res.json()["stably_non_rational"] is True
    assert client.get("/api/voisin-ch0/metrics").status_code == 200


def test_ct_pirutka_routes():
    assert client.get("/api/ct-pirutka/families").status_code == 200
    res = client.post(
        "/api/ct-pirutka/evaluate-unramified",
        json={"family_id": "t-ctp", "cohomology_degree": 3},
    )
    assert res.status_code == 200
    assert res.json()["unramified_obstruction"] is True
    assert client.get("/api/ct-pirutka/metrics").status_code == 200


def test_planetary_heliopause_routes():
    assert client.get("/api/planetary-heliopause/nodes").status_code == 200
    res = client.post(
        "/api/planetary-heliopause/harvest-pickup-power",
        json={"node_id": "heliopause-nose-01", "ena_flux_kev": 4.5},
    )
    assert res.status_code == 200
    assert res.json()["nominal_baseload_gw"] == 13.500
    assert client.get("/api/planetary-heliopause/metrics").status_code == 200
