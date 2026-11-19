import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional


class TachyonAntiEntropyShieldService:
    def __init__(self, ledger_path: Optional[Path] = None):
        if ledger_path is None:
            self.ledger_path = (
                Path(__file__).resolve().parent.parent.parent.parent
                / "artifacts"
                / "security"
                / "tachyon_anti_entropy_shield_ledger.json"
            )
        else:
            self.ledger_path = Path(ledger_path)

        self._ensure_ledger()

    def _ensure_ledger(self) -> None:
        if not self.ledger_path.exists():
            default_state = {
                "shield_id": "TAES-NONHERMITIAN-PT-01",
                "pt_symmetry_breaking_threshold_gev": 9.42e18,
                "negative_entropy_rate_j_k_sec": -6.85e26,
                "tachyon_condensate_density_gev_m3": 4.15e22,
                "decoherence_damping_factor_pct": 99.9994,
                "active_shield_sectors": 4,
                "last_quench_timestamp": datetime.now(timezone.utc).isoformat(),
                "shield_sectors": [
                    {
                        "sector_id": "TAES-SECTOR-PRIME",
                        "sector_name": "Galactic Central PT-Symmetric Aegis",
                        "condensate_pressure_gpa": 7.8e15,
                        "entropy_suppression_pct": 99.9998,
                        "non_unitary_quench_rate_mhz": 420.5,
                        "status": "PT_SYMMETRIC_UNBROKEN",
                    },
                    {
                        "sector_id": "TAES-SECTOR-INNER",
                        "sector_name": "Inner Spiral Arm Tachyon Matrix",
                        "condensate_pressure_gpa": 6.2e15,
                        "entropy_suppression_pct": 99.9992,
                        "non_unitary_quench_rate_mhz": 380.2,
                        "status": "PT_SYMMETRIC_UNBROKEN",
                    },
                    {
                        "sector_id": "TAES-SECTOR-PERSEUS",
                        "sector_name": "Perseus Quadrant Condensate Field",
                        "condensate_pressure_gpa": 5.9e15,
                        "entropy_suppression_pct": 99.9989,
                        "non_unitary_quench_rate_mhz": 365.0,
                        "status": "PT_SYMMETRIC_UNBROKEN",
                    },
                    {
                        "sector_id": "TAES-SECTOR-VOID",
                        "sector_name": "Outer Void Decoupling Perimeter",
                        "condensate_pressure_gpa": 4.8e15,
                        "entropy_suppression_pct": 99.9985,
                        "non_unitary_quench_rate_mhz": 310.8,
                        "status": "CALIBRATION_SYNCHRONIZED",
                    },
                ],
                "quench_events": [],
            }
            self.ledger_path.parent.mkdir(parents=True, exist_ok=True)
            with open(self.ledger_path, "w", encoding="utf-8") as f:
                json.dump(default_state, f, indent=2)

    def _read_ledger(self) -> Dict[str, Any]:
        with open(self.ledger_path, "r", encoding="utf-8") as f:
            return json.load(f)

    def _write_ledger(self, data: Dict[str, Any]) -> None:
        with open(self.ledger_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    def get_status(self) -> Dict[str, Any]:
        data = self._read_ledger()
        return {
            "shield_id": data.get("shield_id", "TAES-NONHERMITIAN-PT-01"),
            "pt_symmetry_breaking_threshold_gev": data.get("pt_symmetry_breaking_threshold_gev", 9.42e18),
            "negative_entropy_rate_j_k_sec": data.get("negative_entropy_rate_j_k_sec", -6.85e26),
            "tachyon_condensate_density_gev_m3": data.get("tachyon_condensate_density_gev_m3", 4.15e22),
            "decoherence_damping_factor_pct": data.get("decoherence_damping_factor_pct", 99.9994),
            "active_shield_sectors": data.get("active_shield_sectors", len(data.get("shield_sectors", []))),
            "last_quench_timestamp": data.get("last_quench_timestamp", datetime.now(timezone.utc).isoformat()),
        }

    def list_sectors(self) -> List[Dict[str, Any]]:
        data = self._read_ledger()
        return data.get("shield_sectors", [])

    def quench_entropy(
        self,
        sector_id: str,
        quench_mode: str = "NON_HERMITIAN_PT_SYMMETRIC",
        delta_entropy_j_k: float = -1.25e24,
    ) -> Dict[str, Any]:
        data = self._read_ledger()
        sectors = data.get("shield_sectors", [])

        sector_match = None
        for s in sectors:
            if s["sector_id"] == sector_id:
                sector_match = s
                break

        if not sector_match:
            sector_match = {
                "sector_id": sector_id,
                "sector_name": f"Dynamic Shield Sector {sector_id}",
                "condensate_pressure_gpa": 6.5e15,
                "entropy_suppression_pct": 99.999,
                "non_unitary_quench_rate_mhz": 395.0,
                "status": "PT_SYMMETRIC_UNBROKEN",
            }
            sectors.append(sector_match)

        sector_match["status"] = "PT_SYMMETRIC_UNBROKEN"

        event = {
            "event_id": f"TAES-QNC-{len(data.get('quench_events', [])) + 1:04d}",
            "sector_id": sector_id,
            "quench_mode": quench_mode,
            "delta_entropy_j_k": delta_entropy_j_k,
            "decoherence_quenched_pct": 99.9998,
            "status": "DECOHERENCE_QUENCHED_SECURE",
            "timestamp": datetime.now(timezone.utc).isoformat(),
        }

        data.setdefault("quench_events", []).append(event)
        data["last_quench_timestamp"] = datetime.now(timezone.utc).isoformat()
        self._write_ledger(data)
        return event
