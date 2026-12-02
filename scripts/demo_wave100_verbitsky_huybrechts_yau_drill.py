from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def main() -> None:
    r1 = client.post(
        "/api/verbitsky-torelli/evaluate-torelli",
        json={"manifold_id": "drill-vt", "teichmuller_component": "Teich_bir_0"},
    )
    assert r1.status_code == 200 and r1.json()["global_torelli_holds"] is True

    r2 = client.post(
        "/api/huybrechts-mukai/evaluate-mukai",
        json={"surface_id": "drill-hm", "rank": 24},
    )
    assert r2.status_code == 200 and r2.json()["hodge_isometry"] is True

    r3 = client.post(
        "/api/yau-calabi/evaluate-metric",
        json={"manifold_id": "drill-cy", "c1_vanishes": True},
    )
    assert r3.status_code == 200 and r3.json()["ricci_flat_metric"] is True

    r4 = client.post(
        "/api/planetary-oort-lens/harvest-sgl-power",
        json={"node_id": "sgl-focal-550au-01", "focal_au": 550.0},
    )
    assert r4.status_code == 200 and r4.json()["nominal_baseload_gw"] == 14.000

    print("WAVE 100 DRILL 4/4 VERIFIED.")


if __name__ == "__main__":
    main()
