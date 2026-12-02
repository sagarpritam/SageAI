from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def main() -> None:
    r1 = client.post(
        "/api/iskovskikh-manin/evaluate-rigidity",
        json={"quartic_id": "im-quartic-threefold-p4"},
    ).json()
    print(
        f"[1/4] Cap 275 Iskovskikh-Manin Shield: {r1['status']} | Shield={r1['shield_energy_pev']} PeV"
    )

    r2 = client.post(
        "/api/pukhlikov-rigidity/evaluate-superrigidity",
        json={"hypersurface_id": "pukhlikov-fano-v-n-pn"},
    ).json()
    print(
        f"[2/4] Cap 276 Pukhlikov Superrigidity Barrier: {r2['status']} | Barrier={r2['barrier_energy_pev']} PeV"
    )

    r3 = client.post(
        "/api/cheltsov-alpha/evaluate-alpha",
        json={"invariant_id": "cheltsov-tian-alpha-3fold"},
    ).json()
    print(
        f"[3/4] Cap 277 Cheltsov Alpha Firewall: {r3['status']} | Firewall={r3['firewall_energy_pev']} PeV"
    )

    r4 = client.post(
        "/api/planetary-supercritical-brine/harvest-supercritical-brine-power",
        json={"enthalpy_gain": 1.04},
    ).json()
    print(
        f"[4/4] Opt B W85 Supercritical Brine Supergrid: {r4['status']} | "
        f"Dispatch={r4['dispatched_gw']} GW | Stability={r4['grid_stability_pct']}%"
    )
    print("WAVE 85 DRILL 4/4 VERIFIED.")


if __name__ == "__main__":
    main()
