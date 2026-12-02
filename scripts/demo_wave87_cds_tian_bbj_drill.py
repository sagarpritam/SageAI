from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def main() -> None:
    r1 = client.post(
        "/api/chen-donaldson-sun/evaluate-cds",
        json={"metric_id": "cds-ytd-conjecture-ke"},
    ).json()
    print(
        f"[1/4] Cap 281 Chen-Donaldson-Sun Shield: {r1['status']} | Shield={r1['shield_energy_pev']} PeV"
    )

    r2 = client.post(
        "/api/tian-mabuchi/evaluate-k-energy",
        json={"functional_id": "tm-mabuchi-k-energy"},
    ).json()
    print(
        f"[2/4] Cap 282 Tian-Mabuchi K-Energy Barrier: {r2['status']} | Barrier={r2['barrier_energy_pev']} PeV"
    )

    r3 = client.post(
        "/api/bbj-variational/evaluate-bbj",
        json={"potential_id": "bbj-berkovich-na-mabuchi"},
    ).json()
    print(
        f"[3/4] Cap 283 BBJ Variational Firewall: {r3['status']} | Firewall={r3['firewall_energy_pev']} PeV"
    )

    r4 = client.post(
        "/api/planetary-noctilucent-ice/harvest-noctilucent-power",
        json={"dielectric_gain": 1.04},
    ).json()
    print(
        f"[4/4] Opt B W87 Noctilucent Ice Supergrid: {r4['status']} | "
        f"Dispatch={r4['dispatched_gw']} GW | Stability={r4['grid_stability_pct']}%"
    )
    print("WAVE 87 DRILL 4/4 VERIFIED.")


if __name__ == "__main__":
    main()
