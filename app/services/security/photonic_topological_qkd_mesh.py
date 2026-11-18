import json
import os
import uuid
from datetime import datetime, timezone
from typing import Dict, Any, List

LEDGER_PATH = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        "../../../artifacts/security/photonic_topological_qkd_ledger.json",
    )
)


class PhotonicTopologicalQkdService:
    def __init__(self, ledger_path: str = LEDGER_PATH):
        self.ledger_path = ledger_path

    def _read_ledger(self) -> Dict[str, Any]:
        if not os.path.exists(self.ledger_path):
            return {
                "network_id": "topological-photonic-qkd-mesh-01",
                "status": "CHIRAL_EDGE_STATE_BACKSCATTER_IMMUNE",
                "substrate_material": "Silicon-on-Insulator (SOI) Valley-Hall Photonic Crystal",
                "operating_wavelength_nm": 1550.0,
                "topological_protection_bandgap_ghz": 450.0,
                "key_generation_rate_gbps": 40.0,
                "quantum_bit_error_rate_pct": 0.42,
                "active_metropolitan_rings": 12,
                "backscattering_suppression_db": 62.5,
                "last_key_routing_timestamp": datetime.now(timezone.utc).isoformat(),
                "waveguides": [],
                "routing_events": [],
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

    def get_posture(self) -> Dict[str, Any]:
        data = self._read_ledger()
        return {
            "network_id": data.get("network_id", "topological-photonic-qkd-mesh-01"),
            "status": data.get("status", "CHIRAL_EDGE_STATE_BACKSCATTER_IMMUNE"),
            "substrate_material": data.get(
                "substrate_material", "Silicon-on-Insulator (SOI) Valley-Hall Photonic Crystal"
            ),
            "operating_wavelength_nm": data.get("operating_wavelength_nm", 1550.0),
            "topological_protection_bandgap_ghz": data.get("topological_protection_bandgap_ghz", 450.0),
            "key_generation_rate_gbps": data.get("key_generation_rate_gbps", 40.0),
            "quantum_bit_error_rate_pct": data.get("quantum_bit_error_rate_pct", 0.42),
            "active_metropolitan_rings": data.get("active_metropolitan_rings", 12),
            "backscattering_suppression_db": data.get("backscattering_suppression_db", 62.5),
            "last_key_routing_timestamp": data.get(
                "last_key_routing_timestamp", datetime.now(timezone.utc).isoformat()
            ),
            "waveguides_count": len(data.get("waveguides", [])),
            "recent_events": data.get("routing_events", [])[-5:],
        }

    def list_waveguides(self) -> List[Dict[str, Any]]:
        data = self._read_ledger()
        return data.get("waveguides", [])

    def route_key(
        self, waveguide_id: str = "topo-guide-london-dc-01", key_bits: int = 512
    ) -> Dict[str, Any]:
        data = self._read_ledger()
        waveguides = data.get("waveguides", [])
        target = next((w for w in waveguides if w.get("waveguide_id") == waveguide_id), None)
        guide_name = target.get("name", waveguide_id) if target else waveguide_id

        event_id = f"TOPO-QKD-{uuid.uuid4().hex[:8].upper()}"
        timestamp = datetime.now(timezone.utc).isoformat()

        event = {
            "event_id": event_id,
            "waveguide_id": waveguide_id,
            "waveguide_name": guide_name,
            "session_key_bits": key_bits,
            "suppression_db": 62.5,
            "timestamp": timestamp,
            "status": "TOPOLOGICAL_KEY_DISPATCHED",
        }

        if "routing_events" not in data:
            data["routing_events"] = []
        data["routing_events"].append(event)
        data["last_key_routing_timestamp"] = timestamp

        self._write_ledger(data)

        return {
            "success": True,
            "receipt_id": event_id,
            "waveguide_id": waveguide_id,
            "waveguide_name": guide_name,
            "session_key_bits": key_bits,
            "suppression_db": 62.5,
            "status": "TOPOLOGICAL_KEY_DISPATCHED",
            "timestamp": timestamp,
        }
