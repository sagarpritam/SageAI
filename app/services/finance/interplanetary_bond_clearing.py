import json
import os
import uuid
from datetime import datetime, timezone
from typing import Dict, Any, List

LEDGER_PATH = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        "../../../artifacts/finance/interplanetary_bond_ledger.json",
    )
)


class InterplanetaryBondClearingService:
    def __init__(self, ledger_path: str = LEDGER_PATH):
        self.ledger_path = ledger_path

    def _read_ledger(self) -> Dict[str, Any]:
        if not os.path.exists(self.ledger_path):
            return {
                "clearinghouse_id": "interplanetary-bond-clearinghouse-01",
                "status": "INTERPLANETARY_SOVEREIGN_DEBT_ACTIVE",
                "regulatory_standard": "Basel IV Solar System Sovereign Credit Accord",
                "total_issued_bonds_usd": 24500000000.0,
                "active_cds_hedging_volume_usd": 8200000000.0,
                "weighted_average_coupon_pct": 3.85,
                "sovereign_backing_reserve_usd": 31200000000.0,
                "lunar_isotope_collateral_ratio_pct": 138.4,
                "participating_sovereign_syndicates": 19,
                "systemic_default_probability_pct": 0.0004,
                "last_debt_auction_timestamp": datetime.now(timezone.utc).isoformat(),
                "tranches": [],
                "cds_contracts": [],
            }
        with open(self.ledger_path, "r", encoding="utf-8") as f:
            return json.load(f)

    def _write_ledger(self, data: Dict[str, Any]) -> None:
        os.makedirs(os.path.dirname(self.ledger_path), exist_ok=True)
        with open(self.ledger_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    def get_summary(self) -> Dict[str, Any]:
        data = self._read_ledger()
        return {
            "clearinghouse_id": data.get(
                "clearinghouse_id", "interplanetary-bond-clearinghouse-01"
            ),
            "status": data.get("status", "INTERPLANETARY_SOVEREIGN_DEBT_ACTIVE"),
            "regulatory_standard": data.get(
                "regulatory_standard", "Basel IV Solar System Sovereign Credit Accord"
            ),
            "total_issued_bonds_usd": data.get(
                "total_issued_bonds_usd", 24500000000.0
            ),
            "active_cds_hedging_volume_usd": data.get(
                "active_cds_hedging_volume_usd", 8200000000.0
            ),
            "weighted_average_coupon_pct": data.get(
                "weighted_average_coupon_pct", 3.85
            ),
            "sovereign_backing_reserve_usd": data.get(
                "sovereign_backing_reserve_usd", 31200000000.0
            ),
            "lunar_isotope_collateral_ratio_pct": data.get(
                "lunar_isotope_collateral_ratio_pct", 138.4
            ),
            "participating_sovereign_syndicates": data.get(
                "participating_sovereign_syndicates", 19
            ),
            "systemic_default_probability_pct": data.get(
                "systemic_default_probability_pct", 0.0004
            ),
            "last_debt_auction_timestamp": data.get(
                "last_debt_auction_timestamp",
                datetime.now(timezone.utc).isoformat(),
            ),
            "tranches_count": len(data.get("tranches", [])),
            "recent_cds_deals": data.get("cds_contracts", [])[-5:],
        }

    def list_tranches(self) -> List[Dict[str, Any]]:
        data = self._read_ledger()
        return data.get("tranches", [])

    def issue_cds(
        self,
        tranche_id: str = "bond-tranche-luna-01",
        notional_usd: float = 250000000.0,
        spread_bps: float = 18.5,
    ) -> Dict[str, Any]:
        data = self._read_ledger()
        tranches = data.get("tranches", [])
        matched = next(
            (t for t in tranches if t.get("tranche_id") == tranche_id), None
        )
        tranche_name = (
            matched.get("name")
            if matched
            else "Lunar Polar Infrastructure Sovereign 10Y"
        )

        cds_id = f"cds-deal-{uuid.uuid4().hex[:8]}"
        timestamp = datetime.now(timezone.utc).isoformat()

        receipt = {
            "cds_id": cds_id,
            "tranche_id": tranche_id,
            "tranche_name": tranche_name,
            "notional_insured_usd": float(notional_usd),
            "spread_bps": float(spread_bps),
            "counterparty": "Sovereign Orbital Syndicate Bank",
            "tenor_years": 5,
            "collateral_ratio_pct": 142.5,
            "timestamp": timestamp,
            "status": "INTERPLANETARY_CDS_SEALED",
            "success": True,
        }

        data["active_cds_hedging_volume_usd"] = (
            data.get("active_cds_hedging_volume_usd", 8200000000.0)
            + float(notional_usd)
        )
        data["last_debt_auction_timestamp"] = timestamp
        if "cds_contracts" not in data:
            data["cds_contracts"] = []
        data["cds_contracts"].append(receipt)
        self._write_ledger(data)
        return receipt
