import json
import os
import uuid
from datetime import datetime, timezone
from typing import Dict, Any, List

LEDGER_PATH = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        "../../../artifacts/security/dark_fiber_soliton_ledger.json",
    )
)


class DarkFiberSolitonService:
    def __init__(self, ledger_path: str = LEDGER_PATH):
        self.ledger_path = ledger_path

    def _read_ledger(self) -> Dict[str, Any]:
        if not os.path.exists(self.ledger_path):
            return {
                "system_id": "dark-fiber-soliton-ring-01",
                "status": "OPTICAL_SOLITON_ENCRYPTION_ACTIVE",
                "fiber_ring_topology": "Transoceanic Dual-Hemisphere Dispersion-Managed Mesh",
                "total_route_length_km": 24500.0,
                "soliton_pulse_width_ps": 1.8,
                "optical_wavelength_nm": 1550.12,
                "line_rate_throughput_tbps": 800.0,
                "active_subsea_cables": 8,
                "dispersion_managed_repeaters": 144,
                "polarization_tracking_accuracy_pct": 99.98,
                "last_soliton_recalibration_timestamp": datetime.now(timezone.utc).isoformat(),
                "cables": [],
                "soliton_events": [],
            }
        with open(self.ledger_path, "r", encoding="utf-8") as f:
            return json.load(f)

    def _write_ledger(self, data: Dict[str, Any]) -> None:
        os.makedirs(os.path.dirname(self.ledger_path), exist_ok=True)
        with open(self.ledger_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    def get_posture(self) -> Dict[str, Any]:
        ledger = self._read_ledger()
        return {
            "system_id": ledger.get("system_id", "dark-fiber-soliton-ring-01"),
            "status": ledger.get("status", "OPTICAL_SOLITON_ENCRYPTION_ACTIVE"),
            "fiber_ring_topology": ledger.get("fiber_ring_topology", "Transoceanic Dual-Hemisphere Dispersion-Managed Mesh"),
            "total_route_length_km": ledger.get("total_route_length_km", 24500.0),
            "soliton_pulse_width_ps": ledger.get("soliton_pulse_width_ps", 1.8),
            "optical_wavelength_nm": ledger.get("optical_wavelength_nm", 1550.12),
            "line_rate_throughput_tbps": ledger.get("line_rate_throughput_tbps", 800.0),
            "active_subsea_cables": ledger.get("active_subsea_cables", 8),
            "dispersion_managed_repeaters": ledger.get("dispersion_managed_repeaters", 144),
            "polarization_tracking_accuracy_pct": ledger.get("polarization_tracking_accuracy_pct", 99.98),
            "last_soliton_recalibration_timestamp": ledger.get("last_soliton_recalibration_timestamp"),
        }

    def list_cables(self) -> List[Dict[str, Any]]:
        ledger = self._read_ledger()
        return ledger.get("cables", [])

    def recalibrate_soliton(
        self, cable_id: str, pulse_bias_mw: float = 12.4
    ) -> Dict[str, Any]:
        ledger = self._read_ledger()
        cables = ledger.get("cables", [])
        matched = next((c for c in cables if c["cable_id"] == cable_id), None)
        if not matched:
            target_name = f"Cable {cable_id}"
        else:
            target_name = matched.get("name", cable_id)
            matched["status"] = "SOLITON_LOCK_OPTIMAL"

        receipt_id = f"SOLITON-REC-{uuid.uuid4().hex[:6].upper()}"
        now_iso = datetime.now(timezone.utc).isoformat()

        event = {
            "event_id": receipt_id,
            "cable_id": cable_id,
            "cable_name": target_name,
            "pulse_bias_mw": pulse_bias_mw,
            "soliton_snr_db": 48.5,
            "timestamp": now_iso,
            "status": "SOLITON_DISPERSION_COMPENSATED",
        }

        if "soliton_events" not in ledger:
            ledger["soliton_events"] = []
        ledger["soliton_events"].append(event)
        ledger["last_soliton_recalibration_timestamp"] = now_iso
        self._write_ledger(ledger)

        return {
            "success": True,
            "receipt_id": receipt_id,
            "cable_id": cable_id,
            "cable_name": target_name,
            "pulse_bias_mw": pulse_bias_mw,
            "soliton_snr_db": 48.5,
            "timestamp": now_iso,
            "status": "SOLITON_DISPERSION_COMPENSATED",
        }
