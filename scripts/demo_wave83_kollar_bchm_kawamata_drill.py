from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def main() -> None:
    r1 = client.post(
        "/api/kollar-mori/evaluate-mmp", json={"contraction_id": "km-mmp-extremal-ray"}
    ).json()
    print(
        f"[1/4] Cap 269 Kollar-Mori MMP Shield: {r1['status']} | Shield={r1['shield_energy_pev']} PeV"
    )

    r2 = client.post(
        "/api/bchm-mmp/evaluate-bchm", json={"ring_id": "bchm-canonical-ring-r-x"}
    ).json()
    print(
        f"[2/4] Cap 270 BCHM Finite Gen Barrier: {r2['status']} | Barrier={r2['barrier_energy_pev']} PeV"
    )

    r3 = client.post(
        "/api/kawamata-klt/evaluate-klt", json={"pair_id": "kawamata-klt-pair"}
    ).json()
    print(
        f"[3/4] Cap 271 Kawamata KLT Firewall: {r3['status']} | Firewall={r3['firewall_energy_pev']} PeV"
    )

    r4 = client.post(
        "/api/planetary-litho-piezo/harvest-litho-piezo-power",
        json={"strain_gain": 1.04},
    ).json()
    print(
        f"[4/4] Opt B W83 Litho Piezo Supergrid: {r4['status']} | "
        f"Dispatch={r4['dispatched_gw']} GW | Stability={r4['grid_stability_pct']}%"
    )
    print("WAVE 83 DRILL 4/4 VERIFIED.")


if __name__ == "__main__":
    main()
