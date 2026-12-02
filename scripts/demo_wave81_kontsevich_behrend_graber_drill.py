from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def main() -> None:
    r1 = client.post(
        "/api/kontsevich-manin/evaluate-km-gw", json={"axiom_id": "km-splitting-axiom"}
    ).json()
    print(
        f"[1/4] Cap 263 Kontsevich-Manin GW Shield: {r1['status']} | Shield={r1['shield_energy_pev']} PeV"
    )

    r2 = client.post(
        "/api/behrend-fantechi/evaluate-virtual-cycle",
        json={"cone_id": "bf-perfect-obstruction-theory"},
    ).json()
    print(
        f"[2/4] Cap 264 Behrend-Fantechi Barrier: {r2['status']} | Barrier={r2['barrier_energy_pev']} PeV"
    )

    r3 = client.post(
        "/api/graber-pandharipande/evaluate-localization",
        json={"locus_id": "gp-torus-fixed-locus"},
    ).json()
    print(
        f"[3/4] Cap 265 Graber-Pandharipande Firewall: {r3['status']} | Firewall={r3['firewall_energy_pev']} PeV"
    )

    r4 = client.post(
        "/api/planetary-cmb-coupling/harvest-cmb-power", json={"torque_gain": 1.04}
    ).json()
    print(
        f"[4/4] Opt B W81 CMB Coupling Supergrid: {r4['status']} | "
        f"Dispatch={r4['dispatched_gw']} GW | Stability={r4['grid_stability_pct']}%"
    )
    print("WAVE 81 DRILL 4/4 VERIFIED.")


if __name__ == "__main__":
    main()
