from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def main() -> None:
    r1 = client.post(
        "/api/schreieder-torsion/evaluate-torsion",
        json={"bundle_id": "drill-schreieder", "dimension": 4, "degree": 8},
    )
    assert r1.status_code == 200 and r1.json()["stably_non_rational"] is True

    r2 = client.post(
        "/api/kt-specialization/evaluate-specialization",
        json={"variety_id": "drill-kt", "burnside_invariant": "Burn_3(k)"},
    )
    assert r2.status_code == 200 and r2.json()["specialization_closed"] is True

    r3 = client.post(
        "/api/nicaise-shinder/evaluate-volume",
        json={"degeneration_id": "drill-ns", "tropical_dim": 3},
    )
    assert r3.status_code == 200 and r3.json()["motivic_obstruction"] is True

    r4 = client.post(
        "/api/planetary-bowwave/harvest-bowwave-power",
        json={"node_id": "bowwave-lism-apex-01", "draping_nt": 0.45},
    )
    assert r4.status_code == 200 and r4.json()["nominal_baseload_gw"] == 13.600

    print("WAVE 96 DRILL 4/4 VERIFIED.")


if __name__ == "__main__":
    main()
