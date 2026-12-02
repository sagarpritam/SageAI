from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_shokurov_rc_routes():
    assert client.get("/api/shokurov-rc/fibrations").status_code == 200
    res = client.post(
        "/api/shokurov-rc/evaluate-rc",
        json={"fibration_id": "t-rc", "dimension": 3, "pl_flip_depth": 2},
    )
    assert res.status_code == 200
    assert res.json()["rationally_connected"] is True
    assert client.get("/api/shokurov-rc/metrics").status_code == 200


def test_siu_plurigenera_routes():
    assert client.get("/api/siu-plurigenera/families").status_code == 200
    res = client.post(
        "/api/siu-plurigenera/evaluate-plurigenera",
        json={"family_id": "t-siu", "genus_order": 3},
    )
    assert res.status_code == 200
    assert res.json()["deformation_invariant"] is True
    assert client.get("/api/siu-plurigenera/metrics").status_code == 200


def test_kawamata_bpf_routes():
    assert client.get("/api/kawamata-bpf/divisors").status_code == 200
    res = client.post(
        "/api/kawamata-bpf/evaluate-bpf",
        json={"divisor_id": "t-bpf", "multiple_m": 12, "nef_and_big": True},
    )
    assert res.status_code == 200
    assert res.json()["semi_ample"] is True
    assert client.get("/api/kawamata-bpf/metrics").status_code == 200


def test_planetary_bowshock_routes():
    assert client.get("/api/planetary-bowshock/nodes").status_code == 200
    res = client.post(
        "/api/planetary-bowshock/harvest-fermi-power",
        json={"node_id": "bowshock-quasi-par-01", "compression_ratio": 3.9},
    )
    assert res.status_code == 200
    assert res.json()["nominal_baseload_gw"] == 13.200
    assert client.get("/api/planetary-bowshock/metrics").status_code == 200
