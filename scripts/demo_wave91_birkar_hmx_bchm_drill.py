from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def main() -> None:
    r1 = client.post(
        "/api/birkar-bab/evaluate-bab",
        json={"family_id": "drill-fano", "epsilon_lc": 0.25, "dimension": 3},
    )
    assert r1.status_code == 200 and r1.json()["bounded"] is True

    r2 = client.post(
        "/api/hmx-acc/evaluate-acc",
        json={"chain_id": "drill-lct", "dimension": 3, "lct_value": 0.75},
    )
    assert r2.status_code == 200 and r2.json()["acc_satisfied"] is True

    r3 = client.post(
        "/api/bchm-mmp/evaluate-mmp",
        json={"run_id": "drill-mmp", "pair_type": "klt_general_type", "flips_count": 7},
    )
    assert r3.status_code == 200 and r3.json()["terminated"] is True

    r4 = client.post(
        "/api/planetary-magnetosheath/harvest-cascade-power",
        json={"node_id": "sheath-subsolar-01", "alfvenic_mach": 5.5},
    )
    assert r4.status_code == 200 and r4.json()["nominal_baseload_gw"] == 13.100

    print("WAVE 91 DRILL 4/4 VERIFIED.")


if __name__ == "__main__":
    main()
