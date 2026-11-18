import json
import os
import uuid
from datetime import datetime, timezone
from typing import Dict, Any, List

LEDGER_PATH = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        "../../../artifacts/finance/sovereign_lunar_ice_syndicate_ledger.json",
    )
)


class SovereignLunarIceSyndicateService:
    def __init__(self, ledger_path: str = LEDGER_PATH):
        self.ledger_path = ledger_path

    def _read_ledger(self) -> Dict[str, Any]:
        if not os.path.exists(self.ledger_path):
            return {
                "syndicate_id": "lunar-ice-hydration-clearing-01",
                "status": "POLAR_VOLATILE_CUSTODY_ACTIVE",
                "custodial_extraction_site": "Shackleton Crater Permanently Shadowed Region (PSR)",
                "total_extracted_polar_ice_metric_tons": 85000.0,
                "electrolyzed_propellant_reserve_lh2_tons": 9444.0,
                "electrolyzed_propellant_reserve_lox_tons": 75556.0,
                "syndicate_valuation_usd": 4850000000.0,
                "cleared_orbital_hydration_hedging_usd": 1920000000.0,
                "ice_purity_pct": 99.85,
                "participating_lunar_orbital_gateways": 14,
                "supported_deep_space_missions": 36,
                "last_custodial_audit_timestamp": datetime.now(timezone.utc).isoformat(),
                "reserves": [],
                "clearing_events": [],
            }
        try:
            with open(self.ledger_path, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            return {}

    def _write_ledger(self, data: Dict[str, Any]) -> None:
        os.makedirs(os.path.dirname(self.ledger_path), exist_ok=True)
        with open(self.ledger_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    def get_summary(self) -> Dict[str, Any]:
        data = self._read_ledger()
        return {
            "syndicate_id": data.get("syndicate_id", "lunar-ice-hydration-clearing-01"),
            "status": data.get("status", "POLAR_VOLATILE_CUSTODY_ACTIVE"),
            "custodial_extraction_site": data.get("custodial_extraction_site", "Shackleton Crater Permanently Shadowed Region (PSR)"),
            "total_extracted_polar_ice_metric_tons": data.get("total_extracted_polar_ice_metric_tons", 85000.0),
            "electrolyzed_propellant_reserve_lh2_tons": data.get("electrolyzed_propellant_reserve_lh2_tons", 9444.0),
            "electrolyzed_propellant_reserve_lox_tons": data.get("electrolyzed_propellant_reserve_lox_tons", 75556.0),
            "syndicate_valuation_usd": data.get("syndicate_valuation_usd", 4850000000.0),
            "cleared_orbital_hydration_hedging_usd": data.get("cleared_orbital_hydration_hedging_usd", 1920000000.0),
            "ice_purity_pct": data.get("ice_purity_pct", 99.85),
            "participating_lunar_orbital_gateways": data.get("participating_lunar_orbital_gateways", 14),
            "supported_deep_space_missions": data.get("supported_deep_space_missions", 36),
            "last_custodial_audit_timestamp": data.get("last_custodial_audit_timestamp", datetime.now(timezone.utc).isoformat()),
            "reserves_count": len(data.get("reserves", [])),
            "recent_events": data.get("clearing_events", [])[-5:],
        }

    def list_reserves(self) -> List[Dict[str, Any]]:
        data = self._read_ledger()
        return data.get("reserves", [])

    def settle_hydration_forward(
        self,
        reserve_id: str = "lunar-ice-res-shackleton-01",
        settlement_usd: float = 45000000.0,
        water_ice_tons: float = 750.0,
    ) -> Dict[str, Any]:
        data = self._read_ledger()
        reserves = data.get("reserves", [])
        target = next((r for r in reserves if r.get("reserve_id") == reserve_id), None)
        reserve_name = target.get("name", reserve_id) if target else reserve_id

        event_id = f"LUNAR-ICE-CLR-{uuid.uuid4().hex[:8].upper()}"
        timestamp = datetime.now(timezone.utc).isoformat()
        lh2_equiv = round(water_ice_tons / 9.0, 1)

        event = {
            "event_id": event_id,
            "reserve_id": reserve_id,
            "reserve_name": reserve_name,
            "settlement_usd": settlement_usd,
            "water_ice_metric_tons_allocated": water_ice_tons,
            "equivalent_lh2_tons": lh2_equiv,
            "mission_counterparty": "Artemis Gateway Deep Space Transit Fleet 03",
            "timestamp": timestamp,
            "status": "LUNAR_HYDRATION_FORWARD_SETTLED",
        }

        data.setdefault("clearing_events", []).append(event)
        data["last_custodial_audit_timestamp"] = timestamp
        self._write_ledger(data)

        return {
            "success": True,
            "receipt_id": event_id,
            "reserve_id": reserve_id,
            "reserve_name": reserve_name,
            "settlement_usd": settlement_usd,
            "water_ice_metric_tons_allocated": water_ice_tons,
            "equivalent_lh2_tons": lh2_equiv,
            "status": "LUNAR_HYDRATION_FORWARD_SETTLED",
            "timestamp": timestamp,
        }
