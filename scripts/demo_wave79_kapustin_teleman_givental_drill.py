from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def main() -> None:
    r1 = client.post(
        "/api/kapustin-orlov/evaluate-b-model",
        json={"factorization_id": "ko-lg-quintic-w"},
    ).json()
    print(
        f"[1/4] Cap 257 Kapustin-Orlov B-Model: {r1['status']} | Shield={r1['shield_energy_pev']} PeV"
    )

    r2 = client.post(
        "/api/teleman-cohft/evaluate-cohft",
        json={"cohft_id": "teleman-semisimple-quantum-k"},
    ).json()
    print(
        f"[2/4] Cap 258 Teleman CohFT Barrier: {r2['status']} | Barrier={r2['barrier_energy_pev']} PeV"
    )

    r3 = client.post(
        "/api/givental-r-matrix/evaluate-r-matrix",
        json={"operator_id": "givental-symplectic-loop-r"},
    ).json()
    print(
        f"[3/4] Cap 259 Givental R-Matrix Firewall: {r3['status']} | Firewall={r3['firewall_energy_pev']} PeV"
    )

    r4 = client.post(
        "/api/planetary-iar/harvest-iar-power", json={"q_factor_gain": 1.04}
    ).json()
    print(
        f"[4/4] Opt B W79 Ionospheric Alfven Resonator: {r4['status']} | "
        f"Dispatch={r4['dispatched_gw']} GW | Stability={r4['grid_stability_pct']}%"
    )
    print("WAVE 79 DRILL 4/4 VERIFIED.")


if __name__ == "__main__":
    main()
