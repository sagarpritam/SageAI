import json
import os
import uuid
from datetime import datetime, timezone
from typing import Dict, Any, List

LEDGER_PATH = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        "../../../artifacts/finance/sovereign_lithium_reserve_ledger.json",
    )
)


class SovereignLithiumReserveService:
    def __init__(self, ledger_path: str = LEDGER_PATH):
        self.ledger_path = ledger_path

    def _read_ledger(self) -> Dict[str, Any]:
        if not os.path.exists(self.ledger_path):
            return {
                "facility_id": "sovereign-lithium-reserve-clearing-01",
                "status": "BATTERY_GRADE_LIOH_ACTIVE",
                "total_physical_reserve_metric_tons": 240000.0,
                "reserve_market_value_usd": 18480000000.0,
                "allocated_warehouse_jurisdictions": "Nevada, Western Australia, Atacama, Saxony",
                "active_battery_swap_volume_usd": 4650000000.0,
                "swap_tenor_months": 12,
                "purity_grade_standard": "BATTERY_GRADE_99_5_PERCENT_LIOH_MONOHYDRATE",
                "participating_gigafactories": 18,
                "last_reserve_swap_timestamp": datetime.now(timezone.utc).isoformat(),
                "facilities": [],
                "swap_events": [],
            }
        with open(self.ledger_path, "r", encoding="utf-8") as f:
            return json.load(f)

    def _write_ledger(self, data: Dict[str, Any]) -> None:
        os.makedirs(os.path.dirname(self.ledger_path), exist_ok=True)
        with open(self.ledger_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    def get_summary(self) -> Dict[str, Any]:
        ledger = self._read_ledger()
        return {
            "facility_id": ledger.get("facility_id", "sovereign-lithium-reserve-clearing-01"),
            "status": ledger.get("status", "BATTERY_GRADE_LIOH_ACTIVE"),
            "total_physical_reserve_metric_tons": ledger.get("total_physical_reserve_metric_tons", 240000.0),
            "reserve_market_value_usd": ledger.get("reserve_market_value_usd", 18480000000.0),
            "allocated_warehouse_jurisdictions": ledger.get("allocated_warehouse_jurisdictions", "Nevada, Western Australia, Atacama, Saxony"),
            "active_battery_swap_volume_usd": ledger.get("active_battery_swap_volume_usd", 4650000000.0),
            "swap_tenor_months": ledger.get("swap_tenor_months", 12),
            "purity_grade_standard": ledger.get("purity_grade_standard", "BATTERY_GRADE_99_5_PERCENT_LIOH_MONOHYDRATE"),
            "participating_gigafactories": ledger.get("participating_gigafactories", 18),
            "last_reserve_swap_timestamp": ledger.get("last_reserve_swap_timestamp"),
        }

    def list_facilities(self) -> List[Dict[str, Any]]:
        ledger = self._read_ledger()
        return ledger.get("facilities", [])

    def execute_reserve_swap(
        self, facility_id: str, swap_amount_usd: float = 150000000.0
    ) -> Dict[str, Any]:
        ledger = self._read_ledger()
        facilities = ledger.get("facilities", [])
        matched = next((f for f in facilities if f["facility_id"] == facility_id), None)
        if not matched:
            target_name = f"Facility {facility_id}"
        else:
            target_name = matched.get("name", facility_id)
            matched["status"] = "ALLOCATED_RESERVED"

        receipt_id = f"LI-SWAP-{uuid.uuid4().hex[:6].upper()}"
        now_iso = datetime.now(timezone.utc).isoformat()
        tons_allocated = round(swap_amount_usd / 77000.0, 1)

        event = {
            "event_id": receipt_id,
            "facility_id": facility_id,
            "facility_name": target_name,
            "swap_amount_usd": swap_amount_usd,
            "lithium_tons_allocated": tons_allocated,
            "timestamp": now_iso,
            "status": "LITHIUM_RESERVE_SWAP_EXECUTED",
        }

        if "swap_events" not in ledger:
            ledger["swap_events"] = []
        ledger["swap_events"].append(event)
        ledger["last_reserve_swap_timestamp"] = now_iso
        self._write_ledger(ledger)

        return {
            "success": True,
            "receipt_id": receipt_id,
            "facility_id": facility_id,
            "facility_name": target_name,
            "swap_amount_usd": swap_amount_usd,
            "lithium_tons_allocated": tons_allocated,
            "timestamp": now_iso,
            "status": "LITHIUM_RESERVE_SWAP_EXECUTED",
        }
