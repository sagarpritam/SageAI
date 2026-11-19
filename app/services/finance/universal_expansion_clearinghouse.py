import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional


class UniversalExpansionClearinghouseService:
    def __init__(self, ledger_path: Optional[Path] = None):
        if ledger_path is None:
            self.ledger_path = (
                Path(__file__).resolve().parent.parent.parent.parent
                / "artifacts"
                / "finance"
                / "universal_expansion_clearinghouse_ledger.json"
            )
        else:
            self.ledger_path = Path(ledger_path)

        self._ensure_ledger()

    def _ensure_ledger(self) -> None:
        if not self.ledger_path.exists():
            default_state = {
                "clearinghouse_id": "UEPC-HUBBLE-DECEL-01",
                "hubble_constant_km_s_mpc": 67.4,
                "dark_energy_equation_of_state_w": -1.02,
                "cosmological_constant_lambda_m2": 1.11e-52,
                "total_securitized_expansion_capital_quadrillion_usd": 340.0,
                "expansion_repo_yield_apy": 13.85,
                "active_derivative_tranches": 4,
                "last_settlement_timestamp": datetime.now(timezone.utc).isoformat(),
                "derivative_tranches": [
                    {
                        "tranche_id": "UEPC-TRANCHE-HUBBLE-01",
                        "tranche_name": "Hubble Metric Acceleration Sovereign Facility",
                        "securitized_quadrillion_usd": 120.0,
                        "horizon_volume_gpc3": 415.0,
                        "yield_apy": 14.5,
                        "jurisdiction": "Cosmic Event Horizon Reserve",
                        "status": "ACTIVE_COLLATERALIZED",
                    },
                    {
                        "tranche_id": "UEPC-TRANCHE-DEUTSCH-02",
                        "tranche_name": "Deceleration Metric Arbitrage Note",
                        "securitized_quadrillion_usd": 95.0,
                        "horizon_volume_gpc3": 320.0,
                        "yield_apy": 13.9,
                        "jurisdiction": "Comoving Volume Treasury",
                        "status": "ACTIVE_COLLATERALIZED",
                    },
                    {
                        "tranche_id": "UEPC-TRANCHE-LAMBDA-03",
                        "tranche_name": "Vacuum Energy Density Perpetual Swap",
                        "securitized_quadrillion_usd": 75.0,
                        "horizon_volume_gpc3": 260.0,
                        "yield_apy": 13.2,
                        "jurisdiction": "Dark Energy Clearing Consortium",
                        "status": "ACTIVE_COLLATERALIZED",
                    },
                    {
                        "tranche_id": "UEPC-TRANCHE-COMOVING-04",
                        "tranche_name": "Super-Horizon Inflaton Liquidity Facility",
                        "securitized_quadrillion_usd": 50.0,
                        "horizon_volume_gpc3": 190.0,
                        "yield_apy": 14.8,
                        "jurisdiction": "Primordial Horizon Union",
                        "status": "ACTIVE_COLLATERALIZED",
                    },
                ],
                "auction_events": [],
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

    def get_summary(self) -> Dict[str, Any]:
        data = self._read_ledger()
        return {
            "clearinghouse_id": data.get("clearinghouse_id", "UEPC-HUBBLE-DECEL-01"),
            "hubble_constant_km_s_mpc": data.get("hubble_constant_km_s_mpc", 67.4),
            "dark_energy_equation_of_state_w": data.get("dark_energy_equation_of_state_w", -1.02),
            "cosmological_constant_lambda_m2": data.get("cosmological_constant_lambda_m2", 1.11e-52),
            "total_securitized_expansion_capital_quadrillion_usd": data.get(
                "total_securitized_expansion_capital_quadrillion_usd", 340.0
            ),
            "expansion_repo_yield_apy": data.get("expansion_repo_yield_apy", 13.85),
            "active_derivative_tranches": data.get("active_derivative_tranches", len(data.get("derivative_tranches", []))),
            "last_settlement_timestamp": data.get("last_settlement_timestamp", datetime.now(timezone.utc).isoformat()),
        }

    def list_tranches(self) -> List[Dict[str, Any]]:
        data = self._read_ledger()
        return data.get("derivative_tranches", [])

    def auction_derivatives(
        self,
        tranche_id: str,
        capital_quadrillion_usd: float = 10.0,
    ) -> Dict[str, Any]:
        data = self._read_ledger()
        tranches = data.get("derivative_tranches", [])

        tranche_match = None
        for t in tranches:
            if t["tranche_id"] == tranche_id:
                tranche_match = t
                break

        if not tranche_match:
            tranche_match = {
                "tranche_id": tranche_id,
                "tranche_name": f"Dynamic Cosmological Tranche {tranche_id}",
                "securitized_quadrillion_usd": 60.0,
                "horizon_volume_gpc3": 250.0,
                "yield_apy": 13.5,
                "jurisdiction": "Cosmic Expansion Treasury",
                "status": "ACTIVE_COLLATERALIZED",
            }
            tranches.append(tranche_match)

        tranche_match["securitized_quadrillion_usd"] = round(
            tranche_match.get("securitized_quadrillion_usd", 0.0) + capital_quadrillion_usd, 2
        )

        current_total = data.get("total_securitized_expansion_capital_quadrillion_usd", 340.0)
        new_total = round(current_total + capital_quadrillion_usd, 2)
        data["total_securitized_expansion_capital_quadrillion_usd"] = new_total

        event = {
            "auction_id": f"AUC-EXP-{len(data.get('auction_events', [])) + 1:04d}",
            "tranche_id": tranche_id,
            "allocated_capital_quadrillion_usd": capital_quadrillion_usd,
            "cleared_yield_apy": tranche_match.get("yield_apy", 13.85),
            "resulting_securitized_total_quadrillion_usd": new_total,
            "status": "EXPANSION_DERIVATIVES_SETTLED_CLEARED",
            "timestamp": datetime.now(timezone.utc).isoformat(),
        }

        data.setdefault("auction_events", []).append(event)
        data["last_settlement_timestamp"] = datetime.now(timezone.utc).isoformat()
        self._write_ledger(data)
        return event
