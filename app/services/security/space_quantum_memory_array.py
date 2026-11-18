import json
import os
import uuid
from datetime import datetime, timezone
from typing import Dict, Any, List

LEDGER_PATH = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        "../../../artifacts/security/space_quantum_memory_ledger.json",
    )
)


class SpaceQuantumMemoryService:
    def __init__(self, ledger_path: str = LEDGER_PATH):
        self.ledger_path = ledger_path

    def _read_ledger(self) -> Dict[str, Any]:
        if not os.path.exists(self.ledger_path):
            return {
                "system_id": "orbital-quantum-memory-constellation-01",
                "status": "ORBITAL_QUANTUM_BUFFER_ACTIVE",
                "memory_medium": "Cryogenic Yttrium Orthosilicate (Y2SiO5:Eu3+) Crystal",
                "optical_coherence_time_ms": 1240.0,
                "photon_storage_fidelity_pct": 98.7,
                "buffered_entangled_pairs": 48500000000.0,
                "orbital_repeater_nodes": 18,
                "active_optical_memory_cells": 72,
                "qber_post_buffer_pct": 0.82,
                "last_buffer_swap_timestamp": datetime.now(timezone.utc).isoformat(),
                "nodes": [],
                "buffer_events": [],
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
            "system_id": ledger.get("system_id", "orbital-quantum-memory-constellation-01"),
            "status": ledger.get("status", "ORBITAL_QUANTUM_BUFFER_ACTIVE"),
            "memory_medium": ledger.get("memory_medium", "Cryogenic Yttrium Orthosilicate (Y2SiO5:Eu3+) Crystal"),
            "optical_coherence_time_ms": ledger.get("optical_coherence_time_ms", 1240.0),
            "photon_storage_fidelity_pct": ledger.get("photon_storage_fidelity_pct", 98.7),
            "buffered_entangled_pairs": ledger.get("buffered_entangled_pairs", 48500000000.0),
            "orbital_repeater_nodes": ledger.get("orbital_repeater_nodes", 18),
            "active_optical_memory_cells": ledger.get("active_optical_memory_cells", 72),
            "qber_post_buffer_pct": ledger.get("qber_post_buffer_pct", 0.82),
            "last_buffer_swap_timestamp": ledger.get("last_buffer_swap_timestamp"),
        }

    def list_nodes(self) -> List[Dict[str, Any]]:
        ledger = self._read_ledger()
        return ledger.get("nodes", [])

    def buffer_quantum_keys(
        self, node_id: str, key_bits: int = 4096
    ) -> Dict[str, Any]:
        ledger = self._read_ledger()
        nodes = ledger.get("nodes", [])
        matched = next((n for n in nodes if n["node_id"] == node_id), None)
        if not matched:
            target_name = f"Node {node_id}"
        else:
            target_name = matched.get("name", node_id)
            matched["status"] = "CRYOGENIC_LOCKED"

        receipt_id = f"SQM-BUF-{uuid.uuid4().hex[:6].upper()}"
        now_iso = datetime.now(timezone.utc).isoformat()

        event = {
            "event_id": receipt_id,
            "node_id": node_id,
            "node_name": target_name,
            "buffered_bits": key_bits,
            "fidelity_pct": 98.9,
            "timestamp": now_iso,
            "status": "ORBITAL_QUANTUM_BUFFER_LOCKED",
        }

        if "buffer_events" not in ledger:
            ledger["buffer_events"] = []
        ledger["buffer_events"].append(event)
        ledger["last_buffer_swap_timestamp"] = now_iso
        self._write_ledger(ledger)

        return {
            "success": True,
            "receipt_id": receipt_id,
            "node_id": node_id,
            "node_name": target_name,
            "buffered_bits": key_bits,
            "fidelity_pct": 98.9,
            "timestamp": now_iso,
            "status": "ORBITAL_QUANTUM_BUFFER_LOCKED",
        }
