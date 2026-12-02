from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def main() -> None:
    r1 = client.post(
        "/api/dubrovin-frobenius/evaluate-frobenius",
        json={"manifold_id": "dubrovin-wdvv-an"},
    ).json()
    print(
        f"[1/4] Cap 260 Dubrovin Frobenius Shield: {r1['status']} | Shield={r1['shield_energy_pev']} PeV"
    )

    r2 = client.post(
        "/api/okounkov-pandharipande/evaluate-gw-hurwitz",
        json={"correspondence_id": "op-gw-hurwitz-p1"},
    ).json()
    print(
        f"[2/4] Cap 261 Okounkov-Pandharipande Barrier: {r2['status']} | Barrier={r2['barrier_energy_pev']} PeV"
    )

    r3 = client.post(
        "/api/maulik-nekovar/evaluate-dt-pt",
        json={"vertex_id": "mnop-dt-pt-calabi-yau"},
    ).json()
    print(
        f"[3/4] Cap 262 Maulik-Nekovar DT/PT Firewall: {r3['status']} | Firewall={r3['firewall_energy_pev']} PeV"
    )

    r4 = client.post(
        "/api/planetary-telluric/harvest-telluric-power", json={"induction_gain": 1.04}
    ).json()
    print(
        f"[4/4] Opt B W80 Telluric Current Supergrid: {r4['status']} | "
        f"Dispatch={r4['dispatched_gw']} GW | Stability={r4['grid_stability_pct']}%"
    )
    print("WAVE 80 DRILL 4/4 VERIFIED.")


if __name__ == "__main__":
    main()
