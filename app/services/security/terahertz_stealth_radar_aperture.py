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
    "security",
    "terahertz_stealth_radar_ledger.json",
)


class TerahertzStealthRadarService:
    def __init__(self, ledger_path: str = LEDGER_PATH):
        self.ledger_path = os.path.abspath(ledger_path)

    def _read_ledger(self) -> Dict[str, Any]:
        if not os.path.exists(self.ledger_path):
            raise FileNotFoundError(f"Terahertz radar ledger not found at {self.ledger_path}")
        with open(self.ledger_path, "r", encoding="utf-8") as f:
            return json.load(f)

    def _write_ledger(self, data: Dict[str, Any]) -> None:
        os.makedirs(os.path.dirname(self.ledger_path), exist_ok=True)
        with open(self.ledger_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    def get_posture(self) -> Dict[str, Any]:
        ledger = self._read_ledger()
        return {
            "system_id": ledger.get("system_id", "thz-metamaterial-counter-stealth-01"),
            "status": ledger.get("status", "QUANTUM_TERAHERTZ_SURVEILLANCE_ACTIVE"),
            "operating_frequency_band_thz": ledger.get("operating_frequency_band_thz", "0.1 - 10.0 THz Metamaterial"),
            "spatial_resolution_submillimeter_mm": ledger.get("spatial_resolution_submillimeter_mm", 0.42),
            "quantum_entangled_photon_pairs_sec": ledger.get("quantum_entangled_photon_pairs_sec", 1.4e14),
            "stealth_ram_penetration_depth_cm": ledger.get("stealth_ram_penetration_depth_cm", 4.8),
            "synthetic_aperture_scan_radius_km": ledger.get("synthetic_aperture_scan_radius_km", 450.0),
            "active_radar_apertures": ledger.get("active_radar_apertures", 12),
            "detected_low_observable_signatures": ledger.get("detected_low_observable_signatures", 28),
            "last_airspace_scan_timestamp": ledger.get("last_airspace_scan_timestamp"),
        }

    def list_apertures(self) -> List[Dict[str, Any]]:
        ledger = self._read_ledger()
        return ledger.get("apertures", [])

    def scan_airspace(
        self, aperture_id: str, scan_sector: str = "Arctic High-Latitude Ingress Corridor"
    ) -> Dict[str, Any]:
        ledger = self._read_ledger()
        apertures = ledger.get("apertures", [])
        matched = next((a for a in apertures if a["aperture_id"] == aperture_id), None)
        if not matched:
            target_name = f"Aperture {aperture_id}"
        else:
            target_name = matched.get("name", aperture_id)
            matched["status"] = "ACTIVE_TRACKING_LOCKED"

        receipt_id = f"THZ-SCAN-{uuid.uuid4().hex[:6].upper()}"
        now_iso = datetime.now(timezone.utc).isoformat()

        event = {
            "event_id": receipt_id,
            "aperture_id": aperture_id,
            "aperture_name": target_name,
            "scan_sector": scan_sector,
            "targets_de_cloaked": 4,
            "ram_penetration_cm": 4.8,
            "timestamp": now_iso,
            "status": "COUNTER_STEALTH_APERTURE_ENGAGED",
        }

        if "scan_events" not in ledger:
            ledger["scan_events"] = []
        ledger["scan_events"].append(event)
        ledger["last_airspace_scan_timestamp"] = now_iso
        self._write_ledger(ledger)

        return {
            "success": True,
            "receipt_id": receipt_id,
            "aperture_id": aperture_id,
            "aperture_name": target_name,
            "scan_sector": scan_sector,
            "targets_de_cloaked": 4,
            "timestamp": now_iso,
            "status": "COUNTER_STEALTH_APERTURE_ENGAGED",
        }
