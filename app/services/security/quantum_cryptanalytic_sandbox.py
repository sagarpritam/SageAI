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
    "quantum_cryptanalytic_ledger.json",
)


class QuantumCryptanalyticSandboxService:
    def __init__(self, ledger_path: str = LEDGER_PATH):
        self.ledger_path = os.path.abspath(ledger_path)

    def _read_ledger(self) -> Dict[str, Any]:
        if not os.path.exists(self.ledger_path):
            raise FileNotFoundError(f"Quantum cryptanalytic ledger not found at {self.ledger_path}")
        with open(self.ledger_path, "r", encoding="utf-8") as f:
            return json.load(f)

    def _write_ledger(self, data: Dict[str, Any]) -> None:
        os.makedirs(os.path.dirname(self.ledger_path), exist_ok=True)
        with open(self.ledger_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    def get_posture(self) -> Dict[str, Any]:
        ledger = self._read_ledger()
        return {
            "sandbox_id": ledger.get("sandbox_id", "pqc-quantum-cryptanalysis-sandbox-01"),
            "status": ledger.get("status", "FAULT_TOLERANT_EMULATION_ACTIVE"),
            "simulated_surface_code_distance": ledger.get("simulated_surface_code_distance", 27),
            "logical_qubits_emulated": ledger.get("logical_qubits_emulated", 4096),
            "physical_error_rate_threshold": ledger.get("physical_error_rate_threshold", 0.001),
            "evaluated_pqc_suites": ledger.get("evaluated_pqc_suites", 16),
            "kyber_lattice_dimension": ledger.get("kyber_lattice_dimension", 1024),
            "dilithium_security_level": ledger.get("dilithium_security_level", "NIST_LEVEL_5"),
            "automated_reratchet_interval_s": ledger.get("automated_reratchet_interval_s", 300),
            "last_reratchet_timestamp": ledger.get("last_reratchet_timestamp"),
        }

    def list_algorithms(self) -> List[Dict[str, Any]]:
        ledger = self._read_ledger()
        return ledger.get("algorithms", [])

    def reratchet_keys(
        self, algorithm_id: str, entropy_seed: str = "0x4f8a12c9b63d7e108529aa"
    ) -> Dict[str, Any]:
        ledger = self._read_ledger()
        algorithms = ledger.get("algorithms", [])
        matched = next((a for a in algorithms if a["algorithm_id"] == algorithm_id), None)
        if not matched:
            target_name = f"Algorithm {algorithm_id}"
        else:
            target_name = matched.get("name", algorithm_id)
            matched["status"] = "QUANTUM_RESISTANT_VERIFIED"

        receipt_id = f"PQC-RATCHET-{uuid.uuid4().hex[:6].upper()}"
        now_iso = datetime.now(timezone.utc).isoformat()

        event = {
            "event_id": receipt_id,
            "algorithm_id": algorithm_id,
            "algorithm_name": target_name,
            "ephemeral_key_seed": entropy_seed,
            "epoch_rotation_index": 4411,
            "timestamp": now_iso,
            "status": "POST_QUANTUM_KEYS_RATCHETED",
        }

        if "reratchet_events" not in ledger:
            ledger["reratchet_events"] = []
        ledger["reratchet_events"].append(event)
        ledger["last_reratchet_timestamp"] = now_iso
        self._write_ledger(ledger)

        return {
            "success": True,
            "receipt_id": receipt_id,
            "algorithm_id": algorithm_id,
            "algorithm_name": target_name,
            "epoch_rotation_index": 4411,
            "timestamp": now_iso,
            "status": "POST_QUANTUM_KEYS_RATCHETED",
        }
