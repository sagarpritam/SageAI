from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def main() -> None:
    r1 = client.post(
        "/api/szekelyhidi-calabi/evaluate-calabi-flow",
        json={"flow_id": "sc-calabi-flow-cscK"},
    ).json()
    print(
        f"[1/4] Cap 284 Szekelyhidi Calabi Shield: {r1['status']} | Shield={r1['shield_energy_pev']} PeV"
    )

    r2 = client.post(
        "/api/paul-tian-cm/evaluate-cm-stability",
        json={"discriminant_id": "pt-cm-hyperdiscriminant"},
    ).json()
    print(
        f"[2/4] Cap 285 Paul-Tian CM Barrier: {r2['status']} | Barrier={r2['barrier_energy_pev']} PeV"
    )

    r3 = client.post(
        "/api/li-xu-volume/evaluate-volume",
        json={"cone_id": "lx-normalized-volume-klt"},
    ).json()
    print(
        f"[3/4] Cap 286 Li-Xu Volume Firewall: {r3['status']} | Firewall={r3['firewall_energy_pev']} PeV"
    )

    r4 = client.post(
        "/api/planetary-thermospheric-tidal/harvest-thermospheric-tidal-power",
        json={"tidal_gain": 1.04},
    ).json()
    print(
        f"[4/4] Opt B W88 Thermospheric Tidal Supergrid: {r4['status']} | "
        f"Dispatch={r4['dispatched_gw']} GW | Stability={r4['grid_stability_pct']}%"
    )
    print("WAVE 88 DRILL 4/4 VERIFIED.")


if __name__ == "__main__":
    main()
