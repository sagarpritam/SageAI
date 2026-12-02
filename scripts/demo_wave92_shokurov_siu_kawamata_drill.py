from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def main() -> None:
    r1 = client.post(
        "/api/shokurov-rc/evaluate-rc",
        json={"fibration_id": "drill-rc", "dimension": 3, "pl_flip_depth": 2},
    )
    assert r1.status_code == 200 and r1.json()["rationally_connected"] is True

    r2 = client.post(
        "/api/siu-plurigenera/evaluate-plurigenera",
        json={"family_id": "drill-siu", "genus_order": 4},
    )
    assert r2.status_code == 200 and r2.json()["deformation_invariant"] is True

    r3 = client.post(
        "/api/kawamata-bpf/evaluate-bpf",
        json={"divisor_id": "drill-bpf", "multiple_m": 6, "nef_and_big": True},
    )
    assert r3.status_code == 200 and r3.json()["semi_ample"] is True

    r4 = client.post(
        "/api/planetary-bowshock/harvest-fermi-power",
        json={"node_id": "bowshock-quasi-par-01", "compression_ratio": 3.8},
    )
    assert r4.status_code == 200 and r4.json()["nominal_baseload_gw"] == 13.200

    print("WAVE 92 DRILL 4/4 VERIFIED.")


if __name__ == "__main__":
    main()
