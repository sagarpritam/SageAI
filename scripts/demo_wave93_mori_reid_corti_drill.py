from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def main() -> None:
    r1 = client.post(
        "/api/mori-bend/evaluate-bend", json={"ray_id": "drill-mori", "dimension": 3}
    )
    assert r1.status_code == 200 and r1.json()["rational_curve_exists"] is True

    r2 = client.post(
        "/api/reid-pagoda/evaluate-flop",
        json={"flop_id": "drill-pagoda", "width_k": 2, "terminal_index": 1},
    )
    assert r2.status_code == 200 and r2.json()["flop_resolved"] is True

    r3 = client.post(
        "/api/corti-rigidity/evaluate-rigidity",
        json={
            "variety_id": "drill-corti",
            "dimension": 3,
            "noether_fano_satisfied": True,
        },
    )
    assert r3.status_code == 200 and r3.json()["birationally_rigid"] is True

    r4 = client.post(
        "/api/planetary-foreshock/harvest-whistler-power",
        json={"node_id": "foreshock-whistler-02", "frequency_hz": 1.0},
    )
    assert r4.status_code == 200 and r4.json()["nominal_baseload_gw"] == 13.300

    print("WAVE 93 DRILL 4/4 VERIFIED.")


if __name__ == "__main__":
    main()
