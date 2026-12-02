from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def main() -> None:
    r1 = client.post(
        "/api/artin-mumford/evaluate-torsion",
        json={"bundle_id": "drill-am", "torsion_order": 2},
    )
    assert r1.status_code == 200 and r1.json()["non_rational_unirational"] is True

    r2 = client.post(
        "/api/voisin-ch0/evaluate-ch0",
        json={"variety_id": "drill-voisin", "dimension": 3, "ch0_trivial": False},
    )
    assert r2.status_code == 200 and r2.json()["stably_non_rational"] is True

    r3 = client.post(
        "/api/ct-pirutka/evaluate-unramified",
        json={"family_id": "drill-ctp", "cohomology_degree": 2},
    )
    assert r3.status_code == 200 and r3.json()["unramified_obstruction"] is True

    r4 = client.post(
        "/api/planetary-heliopause/harvest-pickup-power",
        json={"node_id": "heliopause-nose-01", "ena_flux_kev": 4.2},
    )
    assert r4.status_code == 200 and r4.json()["nominal_baseload_gw"] == 13.500

    print("WAVE 95 DRILL 4/4 VERIFIED.")


if __name__ == "__main__":
    main()
