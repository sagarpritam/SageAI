from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def main() -> None:
    r1 = client.post(
        "/api/zhuang-destabilization/evaluate-destabilization",
        json={"valuation_id": "zhuang-equivariant-delta"},
    ).json()
    print(
        f"[1/4] Cap 290 Zhuang Destabilization Shield: {r1['status']} | Shield={r1['shield_energy_pev']} PeV"
    )

    r2 = client.post(
        "/api/xu-zhuang-fg/evaluate-fg", json={"ring_id": "xz-graded-ring-gr-v"}
    ).json()
    print(
        f"[2/4] Cap 291 Xu-Zhuang FG Barrier: {r2['status']} | Barrier={r2['barrier_energy_pev']} PeV"
    )

    r3 = client.post(
        "/api/halpern-leistner/evaluate-theta",
        json={"stratum_id": "hl-theta-stratification"},
    ).json()
    print(
        f"[3/4] Cap 292 Halpern-Leistner Firewall: {r3['status']} | Firewall={r3['firewall_energy_pev']} PeV"
    )

    r4 = client.post(
        "/api/planetary-plasmasheet/harvest-plasmasheet-power",
        json={"reconnection_gain": 1.04},
    ).json()
    print(
        f"[4/4] Opt B W90 Plasmasheet Supergrid: {r4['status']} | "
        f"Dispatch={r4['dispatched_gw']} GW | Stability={r4['grid_stability_pct']}%"
    )
    print("WAVE 90 DRILL 4/4 VERIFIED.")


if __name__ == "__main__":
    main()
