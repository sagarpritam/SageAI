import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional


class SyndicatedDebtExchangeService:
    def __init__(self, ledger_path: Optional[Path] = None):
        if ledger_path is None:
            self.ledger_path = (
                Path(__file__).resolve().parent.parent.parent.parent
                / "artifacts"
                / "finance"
                / "syndicated_debt_exchange_ledger.json"
            )
        else:
            self.ledger_path = Path(ledger_path)

        self._ensure_ledger()

    def _ensure_ledger(self) -> None:
        if not self.ledger_path.exists():
            default_state = {
                "exchange_id": "CSDE-KARDASHEV-MULTI-01",
                "total_syndicated_debt_quadrillion_usd": 128.4,
                "dark_energy_collateral_ratio": 2.85,
                "cosmological_maturity_years": 1000000000000,
                "average_coupon_rate_pct": 8.75,
                "active_debt_facilities": 4,
                "last_auction_timestamp": datetime.now(timezone.utc).isoformat(),
                "debt_facilities": [
                    {
                        "facility_id": "CSDE-VIRGO-01",
                        "facility_name": "Virgo Supercluster Dark Energy Expansion Tranche",
                        "debt_issuance_quadrillion_usd": 42.0,
                        "coupon_rate_pct": 8.9,
                        "collateral_void_volume_mpc3": 150000.0,
                        "status": "SYNDICATED_INVESTMENT_GRADE",
                    },
                    {
                        "facility_id": "CSDE-LANI-02",
                        "facility_name": "Laniakea Great Attractor Gravitational Debt Note",
                        "debt_issuance_quadrillion_usd": 36.5,
                        "coupon_rate_pct": 8.4,
                        "collateral_void_volume_mpc3": 120000.0,
                        "status": "SYNDICATED_INVESTMENT_GRADE",
                    },
                    {
                        "facility_id": "CSDE-COMA-03",
                        "facility_name": "Coma Cluster Intracluster Medium Infrastructure Bond",
                        "debt_issuance_quadrillion_usd": 28.0,
                        "coupon_rate_pct": 9.1,
                        "collateral_void_volume_mpc3": 95000.0,
                        "status": "SYNDICATED_INVESTMENT_GRADE",
                    },
                    {
                        "facility_id": "CSDE-SHAPLEY-04",
                        "facility_name": "Shapley Supercluster Cosmological Expansion Syndication",
                        "debt_issuance_quadrillion_usd": 21.9,
                        "coupon_rate_pct": 8.6,
                        "collateral_void_volume_mpc3": 80000.0,
                        "status": "SYNDICATED_INVESTMENT_GRADE",
                    },
                ],
                "issuance_ledger": [],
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

    def get_exchange_summary(self) -> Dict[str, Any]:
        data = self._read_ledger()
        return {
            "exchange_id": data.get("exchange_id", "CSDE-KARDASHEV-MULTI-01"),
            "total_syndicated_debt_quadrillion_usd": data.get("total_syndicated_debt_quadrillion_usd", 128.4),
            "dark_energy_collateral_ratio": data.get("dark_energy_collateral_ratio", 2.85),
            "cosmological_maturity_years": data.get("cosmological_maturity_years", 1000000000000),
            "average_coupon_rate_pct": data.get("average_coupon_rate_pct", 8.75),
            "active_debt_facilities": len(data.get("debt_facilities", [])),
            "last_auction_timestamp": data.get("last_auction_timestamp"),
        }

    def get_debt_facilities(self) -> List[Dict[str, Any]]:
        data = self._read_ledger()
        return data.get("debt_facilities", [])

    def issue_syndicated_debt(
        self, facility_id: str, syndicated_capital_quadrillion_usd: float
    ) -> Dict[str, Any]:
        data = self._read_ledger()
        facilities = data.get("debt_facilities", [])
        target_fac = next((f for f in facilities if f["facility_id"] == facility_id), None)

        if not target_fac:
            raise ValueError(f"Debt facility {facility_id} not found in Syndicated Debt Exchange registry.")

        if syndicated_capital_quadrillion_usd <= 0:
            raise ValueError("Syndicated capital must be greater than 0 quadrillion USD.")

        new_fac_debt = round(target_fac.get("debt_issuance_quadrillion_usd", 30.0) + syndicated_capital_quadrillion_usd, 3)
        target_fac["debt_issuance_quadrillion_usd"] = new_fac_debt

        new_total_debt = round(data.get("total_syndicated_debt_quadrillion_usd", 128.4) + syndicated_capital_quadrillion_usd, 3)
        data["total_syndicated_debt_quadrillion_usd"] = new_total_debt

        timestamp = datetime.now(timezone.utc).isoformat()
        data["last_auction_timestamp"] = timestamp

        issuance_id = f"ISS-CSDE-{len(data.get('issuance_ledger', [])) + 301}"
        receipt = {
            "issuance_id": issuance_id,
            "facility_id": facility_id,
            "syndicated_capital_quadrillion_usd": float(syndicated_capital_quadrillion_usd),
            "cleared_coupon_rate_pct": target_fac.get("coupon_rate_pct", 8.8),
            "resulting_total_debt_quadrillion_usd": new_total_debt,
            "status": "AUCTION_CLEARED_SETTLED",
            "timestamp": timestamp,
        }

        history = data.get("issuance_ledger", [])
        history.append(receipt)
        data["issuance_ledger"] = history[-50:]

        self._write_ledger(data)
        return receipt
