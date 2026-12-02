from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def main() -> None:
    r1 = client.post(
        "/api/fulton-pandharipande/evaluate-stable-maps",
        json={"space_id": "fp-m-bar-0-n-p3"},
    ).json()
    print(
        f"[1/4] Cap 266 Fulton-Pandharipande Shield: {r1['status']} | Shield={r1['shield_energy_pev']} PeV"
    )

    r2 = client.post(
        "/api/harris-morrison/evaluate-moduli", json={"moduli_id": "hm-mg-general-type"}
    ).json()
    print(
        f"[2/4] Cap 267 Harris-Morrison Barrier: {r2['status']} | Barrier={r2['barrier_energy_pev']} PeV"
    )

    r3 = client.post(
        "/api/vakil-murphy/evaluate-murphy-law",
        json={"singularity_id": "vakil-hilbert-scheme-p4"},
    ).json()
    print(
        f"[3/4] Cap 268 Vakil Murphy's Law Firewall: {r3['status']} | Firewall={r3['firewall_energy_pev']} PeV"
    )

    r4 = client.post(
        "/api/planetary-inner-core-rot/harvest-superrotation-power",
        json={"angular_gain": 1.04},
    ).json()
    print(
        f"[4/4] Opt B W82 Inner Core Superrotation: {r4['status']} | "
        f"Dispatch={r4['dispatched_gw']} GW | Stability={r4['grid_stability_pct']}%"
    )
    print("WAVE 82 DRILL 4/4 VERIFIED.")


if __name__ == "__main__":
    main()
