import json
import os
import hashlib
from datetime import datetime, timezone
from typing import Dict, Any, List

class FsoUrbanMeshService:
    def __init__(self, ledger_path: str = None):
        if ledger_path is None:
            # 4 levels up: app/services/infrastructure/service.py -> app/services/infrastructure -> app/services -> app -> root
            root_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
            self.ledger_path = os.path.join(root_dir, "artifacts", "infrastructure", "fso_urban_mesh_ledger.json")
        else:
            self.ledger_path = ledger_path

    def _read_ledger(self) -> Dict[str, Any]:
        if not os.path.exists(self.ledger_path):
            raise FileNotFoundError(f"FSO Urban Mesh ledger not found at {self.ledger_path}")
        with open(self.ledger_path, "r", encoding="utf-8") as f:
            return json.load(f)

    def _write_ledger(self, data: Dict[str, Any]) -> None:
        os.makedirs(os.path.dirname(self.ledger_path), exist_ok=True)
        with open(self.ledger_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    def get_mesh_telemetry(self) -> Dict[str, Any]:
        ledger = self._read_ledger()
        return {
            "mesh_id": ledger.get("mesh_id", "fso-metro-terabit-mesh-01"),
            "status": ledger.get("status", "TURBULENCE_COMPENSATED_ACTIVE"),
            "total_optical_transceivers": ledger.get("total_optical_transceivers", 24),
            "aggregate_bandwidth_tbps": ledger.get("aggregate_bandwidth_tbps", 19.2),
            "laser_wavelength_nm": ledger.get("laser_wavelength_nm", 1550),
            "adaptive_optics_correction_hz": ledger.get("adaptive_optics_correction_hz", 10000),
            "optical_beam_divergence_mrad": ledger.get("optical_beam_divergence_mrad", 0.15),
            "atmospheric_availability_pct": ledger.get("atmospheric_availability_pct", 99.999),
            "average_urban_latency_us": ledger.get("average_urban_latency_us", 12.8),
            "weather_degradation_margin_db": ledger.get("weather_degradation_margin_db", 38.5)
        }

    def get_links(self) -> List[Dict[str, Any]]:
        ledger = self._read_ledger()
        return ledger.get("links", [])

    def calibrate_optics(self, link_id: str = "fso-link-nyse-nj") -> Dict[str, Any]:
        ledger = self._read_ledger()
        links = ledger.get("links", [])
        
        target = next((l for l in links if l.get("link_id") == link_id), None)
        if not target:
            target = links[0] if links else {"link_id": link_id, "link_name": "Target FSO Link"}

        now_str = datetime.now(timezone.utc).isoformat()
        receipt_id = f"FSO-CALIB-{int(datetime.now(timezone.utc).timestamp())}"
        
        target["beam_steering_status"] = "LOCKED_SUB_MICRORADIAN"
        target["status"] = "OPERATIONAL_ULTRA_LOW_LATENCY"
        target["optical_snr_db"] = round(target.get("optical_snr_db", 34.0) + 0.5, 1)

        calib_entry = {
            "receipt_id": receipt_id,
            "link_id": target.get("link_id"),
            "wavefront_correction_mode": "DEFORMABLE_MIRROR_CLOSED_LOOP",
            "residual_jitter_urad": 0.06,
            "packet_loss_rate": "1e-12",
            "calibrated_snr_db": target["optical_snr_db"],
            "timestamp": now_str,
            "status": "ADAPTIVE_OPTICS_LOCKED"
        }

        if "calibration_records" not in ledger:
            ledger["calibration_records"] = []
        ledger["calibration_records"].insert(0, calib_entry)
        ledger["calibration_records"] = ledger["calibration_records"][:20]

        self._write_ledger(ledger)

        return {
            "success": True,
            "receipt_id": receipt_id,
            "link_id": target.get("link_id"),
            "calibrated_snr_db": target["optical_snr_db"],
            "residual_jitter_urad": 0.06,
            "wavefront_correction_mode": "DEFORMABLE_MIRROR_CLOSED_LOOP",
            "timestamp": now_str,
            "status": "ADAPTIVE_OPTICS_LOCKED"
        }

fso_urban_mesh = FsoUrbanMeshService()