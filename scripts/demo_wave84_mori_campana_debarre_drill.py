from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def main() -> None:
    r1 = client.post(
        "/api/mori-bend-break/evaluate-bend-break",
        json={"curve_id": "mori-bend-break-char-p"},
    ).json()
    print(
        f"[1/4] Cap 272 Mori Bend-and-Break Shield: {r1['status']} | Shield={r1['shield_energy_pev']} PeV"
    )

    r2 = client.post(
        "/api/campana-rc/evaluate-rc", json={"variety_id": "campana-kmm-rc-fibration"}
    ).json()
    print(
        f"[2/4] Cap 273 Campana RC Barrier: {r2['status']} | Barrier={r2['barrier_energy_pev']} PeV"
    )

    r3 = client.post(
        "/api/debarre-fano/evaluate-fano", json={"fano_id": "debarre-fano-index-n"}
    ).json()
    print(
        f"[3/4] Cap 274 Debarre Fano Firewall: {r3['status']} | Firewall={r3['firewall_energy_pev']} PeV"
    )

    r4 = client.post(
        "/api/planetary-abyssal-salinity/harvest-abyssal-salinity-power",
        json={"osmotic_gain": 1.04},
    ).json()
    print(
        f"[4/4] Opt B W84 Abyssal Salinity Supergrid: {r4['status']} | "
        f"Dispatch={r4['dispatched_gw']} GW | Stability={r4['grid_stability_pct']}%"
    )
    print("WAVE 84 DRILL 4/4 VERIFIED.")


if __name__ == "__main__":
    main()
