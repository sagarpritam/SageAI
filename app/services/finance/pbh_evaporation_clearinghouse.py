import json
import os
from typing import Dict, Any, List
from datetime import datetime, timezone

LEDGER_PATH = os.path.join(
    os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(__file__)))),
    "artifacts",
    "finance",
    "pbh_evaporation_clearinghouse_ledger.json"
)

class PbhEvaporationClearinghouseService:
    def __init__(self, ledger_path: str = LEDGER_PATH):
        self.ledger_path = ledger_path
        self._ensure_ledger()

    def _ensure_ledger(self) -> None:
        if not os.path.exists(self.ledger_path):
            os.makedirs(os.path.dirname(self.ledger_path), exist_ok=True)
            default_data = {
                "exchange_id": "PBHE-HAWKING-DECAY-01",
                "average_pbh_mass_kg": 1.25e11,
                "hawking_temperature_kelvin": 9.82e11,
                "runaway_evaporation_luminosity_watts": 2.45e17,
                "entropy_exhaustion_time_horizon_years": 42.5,
                "total_securitized_evaporation_capital_quadrillion_usd": 510.0,
                "annualized_decay_spread_apy": 18.4,
                "active_evaporation_tranches": 4,
                "evaporation_tranches": [
                    {
                        "tranche_id": "PBHE-TRANCHE-ULTRAFAST-BURST",
                        "tranche_name": "Final-Stage Sub-Second Gamma Flash Tranche",
                        "pbh_mass_range_kg": "1.0e9 - 1.0e10",
                        "hawking_temp_kelvin": 1.22e14,
                        "notional_hedged_quadrillion_usd": 150.0,
                        "derivative_coupon_yield_apy": 24.5,
                        "risk_rating": "AAA-PRIMORDIAL",
                        "status": "SETTLED_HEDGED"
                    },
                    {
                        "tranche_id": "PBHE-TRANCHE-CENTURY-DECAY",
                        "tranche_name": "Decadal Hawking Steady Decay Tranche",
                        "pbh_mass_range_kg": "1.0e10 - 5.0e10",
                        "hawking_temp_kelvin": 2.45e13,
                        "notional_hedged_quadrillion_usd": 140.0,
                        "derivative_coupon_yield_apy": 19.2,
                        "risk_rating": "AA-COSMIC",
                        "status": "SETTLED_HEDGED"
                    },
                    {
                        "tranche_id": "PBHE-TRANCHE-MILLENNIAL-HORIZON",
                        "tranche_name": "Millennial Primordial Horizon Preservation Tranche",
                        "pbh_mass_range_kg": "5.0e10 - 1.5e11",
                        "hawking_temp_kelvin": 8.18e12,
                        "notional_hedged_quadrillion_usd": 120.0,
                        "derivative_coupon_yield_apy": 16.5,
                        "risk_rating": "A-RELIC",
                        "status": "SETTLED_HEDGED"
                    },
                    {
                        "tranche_id": "PBHE-TRANCHE-EQUATORIAL-RESERVE",
                        "tranche_name": "Equatorial Accretion Backstop Liquidity Tranche",
                        "pbh_mass_range_kg": "1.5e11 - 5.0e11",
                        "hawking_temp_kelvin": 2.73e12,
                        "notional_hedged_quadrillion_usd": 100.0,
                        "derivative_coupon_yield_apy": 13.4,
                        "risk_rating": "AA-COSMIC",
                        "status": "SETTLED_HEDGED"
                    }
                ],
                "last_settlement_epoch": datetime.now(timezone.utc).isoformat()
            }
            with open(self.ledger_path, "w", encoding="utf-8") as f:
                json.dump(default_data, f, indent=2)

    def _read_ledger(self) -> Dict[str, Any]:
        with open(self.ledger_path, "r", encoding="utf-8") as f:
            return json.load(f)

    def _write_ledger(self, data: Dict[str, Any]) -> None:
        with open(self.ledger_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    def get_market_summary(self) -> Dict[str, Any]:
        data = self._read_ledger()
        return {
            "exchange_id": data.get("exchange_id", "PBHE-HAWKING-DECAY-01"),
            "hawking_temperature_kelvin": data.get("hawking_temperature_kelvin", 9.82e11),
            "runaway_evaporation_luminosity_watts": data.get("runaway_evaporation_luminosity_watts", 2.45e17),
            "entropy_exhaustion_time_horizon_years": data.get("entropy_exhaustion_time_horizon_years", 42.5),
            "total_securitized_evaporation_capital_quadrillion_usd": data.get("total_securitized_evaporation_capital_quadrillion_usd", 510.0),
            "annualized_decay_spread_apy": data.get("annualized_decay_spread_apy", 18.4),
            "active_evaporation_tranches": data.get("active_evaporation_tranches", len(data.get("evaporation_tranches", []))),
            "last_settlement_epoch": data.get("last_settlement_epoch", datetime.now(timezone.utc).isoformat())
        }

    def list_tranches(self) -> List[Dict[str, Any]]:
        data = self._read_ledger()
        return data.get("evaporation_tranches", [])

    def hedge_evaporation_derivative(self, tranche_id: str, hedge_amount_quadrillion_usd: float = 15.0) -> Dict[str, Any]:
        data = self._read_ledger()
        tranches = data.get("evaporation_tranches", [])
        found = False
        for t in tranches:
            if t.get("tranche_id") == tranche_id:
                t["notional_hedged_quadrillion_usd"] = t.get("notional_hedged_quadrillion_usd", 100.0) + hedge_amount_quadrillion_usd
                t["status"] = "HEDGE_AUCTION_CLEARED_CONFIRMED"
                found = True
                break

        now_str = datetime.now(timezone.utc).isoformat()
        data["last_settlement_epoch"] = now_str
        self._write_ledger(data)

        return {
            "hedge_id": f"PBHE-HEDGE-{int(datetime.now(timezone.utc).timestamp())}",
            "tranche_id": tranche_id,
            "hedge_volume_quadrillion_usd": hedge_amount_quadrillion_usd,
            "yield_locked_apy": 21.6,
            "status": "HAWKING_EVAPORATION_HEDGE_SETTLED",
            "timestamp": now_str
        }

pbh_evaporation_clearinghouse_service = PbhEvaporationClearinghouseService()
