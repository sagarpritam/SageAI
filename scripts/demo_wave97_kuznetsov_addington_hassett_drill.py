from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def main() -> None:
    r1 = client.post(
        "/api/kuznetsov-hpd/evaluate-hpd",
        json={"category_id": "drill-hpd", "lefschetz_length": 3},
    )
    assert r1.status_code == 200 and r1.json()["hpd_dual_exists"] is True

    r2 = client.post(
        "/api/addington-thomas/evaluate-k3",
        json={"fourfold_id": "drill-at", "discriminant_d": 14},
    )
    assert r2.status_code == 200 and r2.json()["k3_associated"] is True

    r3 = client.post(
        "/api/hassett-nl/evaluate-divisor",
        json={"divisor_id": "drill-nl", "discriminant_d": 26},
    )
    assert r3.status_code == 200 and r3.json()["admissible"] is True

    r4 = client.post(
        "/api/planetary-heliotail/harvest-heliotail-power",
        json={"node_id": "heliotail-port-01", "lyman_rayleighs": 850.0},
    )
    assert r4.status_code == 200 and r4.json()["nominal_baseload_gw"] == 13.700

    print("WAVE 97 DRILL 4/4 VERIFIED.")


if __name__ == "__main__":
    main()
