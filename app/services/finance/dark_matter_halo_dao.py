import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional


class DarkMatterHaloDAOService:
    def __init__(self, ledger_path: Optional[Path] = None):
        if ledger_path is None:
            self.ledger_path = (
                Path(__file__).resolve().parent.parent.parent.parent
                / "artifacts"
                / "finance"
                / "dark_matter_halo_dao_ledger.json"
            )
        else:
            self.ledger_path = Path(ledger_path)

        self._ensure_ledger()

    def _ensure_ledger(self) -> None:
        if not self.ledger_path.exists():
            default_state = {
                "dao_id": "DMH-SECURITIZATION-DAO-01",
                "total_underwritten_halo_mass_m_sun": 1.45e12,
                "virial_velocity_dispersion_km_s": 225.0,
                "total_securitized_capital_quadrillion_usd": 210.5,
                "gravitational_repo_yield_apy": 11.45,
                "active_halo_tranches": 4,
                "last_issuance_timestamp": datetime.now(timezone.utc).isoformat(),
                "halo_tranches": [
                    {
                        "tranche_id": "DMH-CORE-NFW-01",
                        "tranche_name": "Navarro-Frenk-White Cuspidal Core Tranche",
                        "securitized_quadrillion_usd": 75.0,
                        "density_profile_rho0_msun_kpc3": 14000000.0,
                        "yield_apy": 12.2,
                        "jurisdiction": "Galactic Core Monetary Reserve",
                        "status": "ACTIVE_COLLATERALIZED",
                    },
                    {
                        "tranche_id": "DMH-INTER-BURK-02",
                        "tranche_name": "Burkert Intermediate Halo Density Bond",
                        "securitized_quadrillion_usd": 58.5,
                        "density_profile_rho0_msun_kpc3": 8200000.0,
                        "yield_apy": 11.5,
                        "jurisdiction": "Orion-Cygnus Sovereign Consortium",
                        "status": "ACTIVE_COLLATERALIZED",
                    },
                    {
                        "tranche_id": "DMH-OUTER-EIN-03",
                        "tranche_name": "Einasto Outer Virial Boundary Note",
                        "securitized_quadrillion_usd": 45.0,
                        "density_profile_rho0_msun_kpc3": 4500000.0,
                        "yield_apy": 10.8,
                        "jurisdiction": "Perseus Outer Arm Treasury",
                        "status": "ACTIVE_COLLATERALIZED",
                    },
                    {
                        "tranche_id": "DMH-SUBHALO-TID-04",
                        "tranche_name": "Magellanic Stream Tidal Subhalo Debenture",
                        "securitized_quadrillion_usd": 32.0,
                        "density_profile_rho0_msun_kpc3": 3100000.0,
                        "yield_apy": 11.0,
                        "jurisdiction": "Satellites Interstellar Union",
                        "status": "ACTIVE_COLLATERALIZED",
                    },
                ],
                "auction_history": [],
            }
            self.ledger_path.parent.mkdir(parents=True, exist_ok=True)
            with open(self.ledger_path, "w", encoding="utf-8") as f:
                json.dump(default_state, f, indent=2)

    def _read_ledger(self) -> Dict[str, Any]:
        with open(self.ledger_path, "r", encoding="utf-8") as f:
            return json.load(f)

    def _write_ledger(self, data: Dict[str, Any]) -> None:
        with open(self.ledger_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    def get_dao_summary(self) -> Dict[str, Any]:
        data = self._read_ledger()
        return {
            "dao_id": data.get("dao_id", "DMH-SECURITIZATION-DAO-01"),
            "total_underwritten_halo_mass_m_sun": data.get("total_underwritten_halo_mass_m_sun", 1.45e12),
            "virial_velocity_dispersion_km_s": data.get("virial_velocity_dispersion_km_s", 225.0),
            "total_securitized_capital_quadrillion_usd": data.get("total_securitized_capital_quadrillion_usd", 210.5),
            "gravitational_repo_yield_apy": data.get("gravitational_repo_yield_apy", 11.45),
            "active_halo_tranches": len(data.get("halo_tranches", [])),
            "last_issuance_timestamp": data.get("last_issuance_timestamp"),
        }

    def get_halo_tranches(self) -> List[Dict[str, Any]]:
        data = self._read_ledger()
        return data.get("halo_tranches", [])

    def auction_halo_notes(
        self, tranche_id: str, capital_quadrillion_usd: float
    ) -> Dict[str, Any]:
        data = self._read_ledger()
        tranches = data.get("halo_tranches", [])
        target_tranche = next((t for t in tranches if t["tranche_id"] == tranche_id), None)

        if not target_tranche:
            raise ValueError(f"Halo tranche {tranche_id} not found in Dark Matter Halo DAO registry.")

        if capital_quadrillion_usd <= 0:
            raise ValueError("Auction capital must be greater than 0 quadrillion USD.")

        new_tranche_amt = round(target_tranche.get("securitized_quadrillion_usd", 50.0) + capital_quadrillion_usd, 3)
        target_tranche["securitized_quadrillion_usd"] = new_tranche_amt

        new_total_capital = round(data.get("total_securitized_capital_quadrillion_usd", 210.5) + capital_quadrillion_usd, 3)
        data["total_securitized_capital_quadrillion_usd"] = new_total_capital

        timestamp = datetime.now(timezone.utc).isoformat()
        data["last_issuance_timestamp"] = timestamp

        auction_id = f"AUC-DMH-{len(data.get('auction_history', [])) + 901}"
        receipt = {
            "auction_id": auction_id,
            "tranche_id": tranche_id,
            "allocated_capital_quadrillion_usd": float(capital_quadrillion_usd),
            "cleared_yield_apy": target_tranche.get("yield_apy", 11.5),
            "resulting_securitized_total_quadrillion_usd": new_total_capital,
            "status": "AUCTION_SETTLED_MINTED",
            "timestamp": timestamp,
        }

        history = data.get("auction_history", [])
        history.append(receipt)
        data["auction_history"] = history[-50:]

        self._write_ledger(data)
        return receipt
