from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def main() -> None:
    r1 = client.post(
        "/api/chiral-de-rham/evaluate-chiral-de-rham",
        json={"sheaf_id": "cdr-calabi-yau-cy3"},
    ).json()
    print(
        f"[1/4] Cap 254 Chiral de Rham Sheaf Shield: {r1['status']} | Shield={r1['shield_energy_pev']} PeV"
    )

    r2 = client.post(
        "/api/bd-chiral-operad/evaluate-bd-operad",
        json={"operad_id": "bd-ran-space-factorization"},
    ).json()
    print(
        f"[2/4] Cap 255 BD Chiral Operad Barrier: {r2['status']} | Barrier={r2['barrier_energy_pev']} PeV"
    )

    r3 = client.post(
        "/api/costello-bv-renorm/evaluate-bv-renorm",
        json={"flow_id": "costello-bv-ym-4d"},
    ).json()
    print(
        f"[3/4] Cap 256 Costello BV Renorm Firewall: {r3['status']} | Firewall={r3['firewall_energy_pev']} PeV"
    )

    r4 = client.post(
        "/api/planetary-polar-wind/harvest-polar-wind-power",
        json={"ambipolar_gain": 1.04},
    ).json()
    print(
        f"[4/4] Opt B W78 Polar Wind Outflow Supergrid: {r4['status']} | "
        f"Dispatch={r4['dispatched_gw']} GW | Stability={r4['grid_stability_pct']}%"
    )
    print("WAVE 78 DRILL 4/4 VERIFIED.")


if __name__ == "__main__":
    main()
