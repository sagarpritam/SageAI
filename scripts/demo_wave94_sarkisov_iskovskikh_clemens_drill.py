from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def main() -> None:
    r1 = client.post(
        "/api/sarkisov-link/evaluate-link",
        json={"link_id": "drill-link", "link_type": "Type_I", "degree_drop": 2},
    )
    assert r1.status_code == 200 and r1.json()["factorized"] is True

    r2 = client.post(
        "/api/iskovskikh-manin/evaluate-quartic",
        json={"quartic_id": "drill-quartic", "degree": 4},
    )
    assert r2.status_code == 200 and r2.json()["non_rational"] is True

    r3 = client.post(
        "/api/clemens-griffiths/evaluate-jacobian",
        json={"jacobian_id": "drill-jac", "h21_dimension": 5},
    )
    assert r3.status_code == 200 and r3.json()["non_rational_cubic"] is True

    r4 = client.post(
        "/api/planetary-icme/harvest-icme-power",
        json={"node_id": "icme-sheath-01", "bz_nt": -18.5},
    )
    assert r4.status_code == 200 and r4.json()["nominal_baseload_gw"] == 13.400

    print("WAVE 94 DRILL 4/4 VERIFIED.")


if __name__ == "__main__":
    main()
