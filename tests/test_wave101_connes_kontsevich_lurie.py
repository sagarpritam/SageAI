from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_connes_spectral_routes():
    assert client.get("/api/connes-spectral/triples").status_code == 200
    res = client.post(
        "/api/connes-spectral/evaluate-spectral",
        json={"triple_id": "ncg-dirac-01", "dirac_gap": 1.5},
    )
    assert res.status_code == 200
    assert res.json()["spectral_action_bounded"] is True
    assert client.get("/api/connes-spectral/metrics").status_code == 200


def test_kontsevich_quant_routes():
    assert client.get("/api/kontsevich-quant/algebras").status_code == 200
    res = client.post(
        "/api/kontsevich-quant/evaluate-star-product",
        json={"algebra_id": "kontsevich-poisson-01", "hbar_order": 5},
    )
    assert res.status_code == 200
    assert res.json()["star_associative"] is True
    assert client.get("/api/kontsevich-quant/metrics").status_code == 200


def test_lurie_topos_routes():
    assert client.get("/api/lurie-topos/sites").status_code == 200
    res = client.post(
        "/api/lurie-topos/evaluate-descent",
        json={"site_id": "lurie-etale-inf-01", "hypercover_depth": 4},
    )
    assert res.status_code == 200
    assert res.json()["hyperdescent_holds"] is True
    assert client.get("/api/lurie-topos/metrics").status_code == 200


def test_planetary_alfven_swarm_routes():
    assert client.get("/api/planetary-alfven-swarm/nodes").status_code == 200
    res = client.post(
        "/api/planetary-alfven-swarm/harvest-alfven-power",
        json={"node_id": "alfven-corona-01", "alfven_mach": 1.4},
    )
    assert res.status_code == 200
    assert res.json()["nominal_baseload_gw"] == 14.100
    assert client.get("/api/planetary-alfven-swarm/metrics").status_code == 200
