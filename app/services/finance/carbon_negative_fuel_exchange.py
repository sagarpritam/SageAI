import json
import os
import uuid
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional

LEDGER_PATH = os.path.join(
    os.path.dirname(__file__),
    "..",
    "..",
    "..",
    "artifacts",
    "finance",
    "carbon_negative_fuel_ledger.json",
)


class CarbonNegativeFuelExchangeService:
    def __init__(self, ledger_path: str = LEDGER_PATH):
        self.ledger_path = os.path.abspath(ledger_path)

    def _read_ledger(self) -> Dict[str, Any]:
        if not os.path.exists(self.ledger_path):
            raise FileNotFoundError(f"Carbon negative fuel ledger not found at {self.ledger_path}")
        with open(self.ledger_path, "r", encoding="utf-8") as f:
            return json.load(f)

    def _write_ledger(self, data: Dict[str, Any]) -> None:
        os.makedirs(os.path.dirname(self.ledger_path), exist_ok=True)
        with open(self.ledger_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    def get_summary(self) -> Dict[str, Any]:
        ledger = self._read_ledger()
        return {
            "exchange_id": ledger.get("exchange_id", "dac-synfuel-energy-clearing-01"),
            "status": ledger.get("status", "SYNTHETIC_COMMODITY_CLEARING_ACTIVE"),
            "total_co2_sequestered_metric_tons": ledger.get("total_co2_sequestered_metric_tons", 1850000.0),
            "daily_synfuel_production_barrels": ledger.get("daily_synfuel_production_barrels", 45000.0),
            "fischer_tropsch_catalytic_efficiency_pct": ledger.get("fischer_tropsch_catalytic_efficiency_pct", 91.4),
            "lifecycle_carbon_intensity_gco2e_per_mj": ledger.get("lifecycle_carbon_intensity_gco2e_per_mj", -24.8),
            "sovereign_strategic_reserve_barrels": ledger.get("sovereign_strategic_reserve_barrels", 1200000.0),
            "cleared_trade_volume_usd": ledger.get("cleared_trade_volume_usd", 1450000000.0),
            "active_refineries": ledger.get("active_refineries", 6),
            "last_fuel_settlement_timestamp": ledger.get("last_fuel_settlement_timestamp"),
        }

    def list_refineries(self) -> List[Dict[str, Any]]:
        ledger = self._read_ledger()
        return ledger.get("refineries", [])

    def settle_contract(
        self, refinery_id: str, barrels: float = 5000.0
    ) -> Dict[str, Any]:
        ledger = self._read_ledger()
        refineries = ledger.get("refineries", [])
        matched = next((r for r in refineries if r["refinery_id"] == refinery_id), None)
        if not matched:
            target_name = f"Refinery {refinery_id}"
        else:
            target_name = matched.get("name", refinery_id)
            matched["status"] = "CONTINUOUS_SYNTHESIS_ACTIVE"

        receipt_id = f"SYNFUEL-TX-{uuid.uuid4().hex[:6].upper()}"
        now_iso = datetime.now(timezone.utc).isoformat()
        settled_usd = barrels * 130.0
        co2_credited = barrels * 0.48

        event = {
            "contract_id": receipt_id,
            "refinery_id": refinery_id,
            "refinery_name": target_name,
            "fuel_barrels_settled": barrels,
            "co2_credited_metric_tons": co2_credited,
            "settled_amount_usd": settled_usd,
            "timestamp": now_iso,
            "status": "DAC_SYNFUEL_DELIVERY_CLEARED",
        }

        if "settlement_events" not in ledger:
            ledger["settlement_events"] = []
        ledger["settlement_events"].append(event)
        ledger["last_fuel_settlement_timestamp"] = now_iso
        self._write_ledger(ledger)

        return {
            "success": True,
            "receipt_id": receipt_id,
            "contract_id": receipt_id,
            "refinery_id": refinery_id,
            "refinery_name": target_name,
            "fuel_barrels_settled": barrels,
            "settled_amount_usd": settled_usd,
            "timestamp": now_iso,
            "status": "DAC_SYNFUEL_DELIVERY_CLEARED",
        }
