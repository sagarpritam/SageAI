from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def main() -> None:
    r1 = client.post(
        "/api/ogrady-hk/evaluate-hk",
        json={"manifold_id": "drill-og10", "dimension": 10},
    )
    assert r1.status_code == 200 and r1.json()["exceptional_hk"] is True

    r2 = client.post(
        "/api/bbf-form/evaluate-bbf",
        json={"form_id": "drill-bbf", "fujiki_constant": 945},
    )
    assert r2.status_code == 200 and r2.json()["bbf_nondegenerate"] is True

    r3 = client.post(
        "/api/markman-torelli/evaluate-torelli",
        json={"orbit_id": "drill-markman", "monodromy_group": "O+(Lambda_OG10)"},
    )
    assert r3.status_code == 200 and r3.json()["torelli_holds"] is True

    r4 = client.post(
        "/api/planetary-cosmic-ray/harvest-gcr-power",
        json={"node_id": "gcr-drift-01", "rigidity_gv": 12.5},
    )
    assert r4.status_code == 200 and r4.json()["nominal_baseload_gw"] == 13.900

    print("WAVE 99 DRILL 4/4 VERIFIED.")


if __name__ == "__main__":
    main()
