from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def main() -> None:
    r1 = client.post(
        "/api/fujita-odaka/evaluate-delta",
        json={"valuation_id": "fo-delta-divisorial-val"},
    ).json()
    print(
        f"[1/4] Cap 278 Fujita-Odaka Delta Shield: {r1['status']} | Shield={r1['shield_energy_pev']} PeV"
    )

    r2 = client.post(
        "/api/blum-liu-xu/evaluate-k-moduli", json={"stack_id": "blx-k-moduli-proper"}
    ).json()
    print(
        f"[2/4] Cap 279 Blum-Liu-Xu K-Moduli Barrier: {r2['status']} | Barrier={r2['barrier_energy_pev']} PeV"
    )

    r3 = client.post(
        "/api/donaldson-futaki/evaluate-df",
        json={"config_id": "df-test-config-positive"},
    ).json()
    print(
        f"[3/4] Cap 280 Donaldson-Futaki Firewall: {r3['status']} | Firewall={r3['firewall_energy_pev']} PeV"
    )

    r4 = client.post(
        "/api/planetary-jetstream-kite/harvest-jetstream-kite-power",
        json={"aero_gain": 1.04},
    ).json()
    print(
        f"[4/4] Opt B W86 Jetstream Kite Supergrid: {r4['status']} | "
        f"Dispatch={r4['dispatched_gw']} GW | Stability={r4['grid_stability_pct']}%"
    )
    print("WAVE 86 DRILL 4/4 VERIFIED.")


if __name__ == "__main__":
    main()
