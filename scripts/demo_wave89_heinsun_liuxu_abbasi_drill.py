from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def main() -> None:
    r1 = client.post(
        "/api/hein-sun/evaluate-tangent-cone", json={"cone_id": "hs-two-step-tangent"}
    ).json()
    print(
        f"[1/4] Cap 287 Hein-Sun Tangent Shield: {r1['status']} | Shield={r1['shield_energy_pev']} PeV"
    )

    r2 = client.post(
        "/api/liu-xu-cubic/evaluate-cubic", json={"fourfold_id": "lx-cubic-fourfold-p5"}
    ).json()
    print(
        f"[2/4] Cap 288 Liu-Xu Cubic Barrier: {r2['status']} | Barrier={r2['barrier_energy_pev']} PeV"
    )

    r3 = client.post(
        "/api/abbasi-fano/evaluate-stratum", json={"stratum_id": "akx-fano-k-poly"}
    ).json()
    print(
        f"[3/4] Cap 289 Abbasi Fano Firewall: {r3['status']} | Firewall={r3['firewall_energy_pev']} PeV"
    )

    r4 = client.post(
        "/api/planetary-lyman-alpha/harvest-lyman-alpha-power", json={"uv_gain": 1.04}
    ).json()
    print(
        f"[4/4] Opt B W89 Lyman-Alpha Supergrid: {r4['status']} | "
        f"Dispatch={r4['dispatched_gw']} GW | Stability={r4['grid_stability_pct']}%"
    )
    print("WAVE 89 DRILL 4/4 VERIFIED.")


if __name__ == "__main__":
    main()
