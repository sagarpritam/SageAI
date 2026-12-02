from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def main() -> None:
    r1 = client.post(
        "/api/bayer-macri/evaluate-stability",
        json={"moduli_id": "drill-bm", "mukai_vector_sq": 2},
    )
    assert r1.status_code == 200 and r1.json()["bridgeland_stable"] is True

    r2 = client.post(
        "/api/ppz-k3/evaluate-category",
        json={"category_id": "drill-ppz", "serre_dim": 2},
    )
    assert r2.status_code == 200 and r2.json()["stability_exists"] is True

    r3 = client.post(
        "/api/debarre-gm/evaluate-gm", json={"variety_id": "drill-gm", "dimension": 4}
    )
    assert r3.status_code == 200 and r3.json()["epw_sextic_dual"] is True

    r4 = client.post(
        "/api/planetary-dust-lorentz/harvest-lorentz-power",
        json={"node_id": "dust-lorentz-01", "charge_to_mass": 1.85},
    )
    assert r4.status_code == 200 and r4.json()["nominal_baseload_gw"] == 13.800

    print("WAVE 98 DRILL 4/4 VERIFIED.")


if __name__ == "__main__":
    main()
