import json
import os
from typing import Dict, Any, List
from datetime import datetime, timezone

LEDGER_PATH = os.path.join(
    os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(__file__)))),
    "artifacts",
    "finance",
    "nuclear_pasta_dao_ledger.json"
)

class NuclearPastaDaoService:
    def __init__(self, ledger_path: str = LEDGER_PATH):
        self.ledger_path = ledger_path
        self._ensure_ledger()

    def _ensure_ledger(self) -> None:
        if not os.path.exists(self.ledger_path):
            os.makedirs(os.path.dirname(self.ledger_path), exist_ok=True)
            default_data = {
                "dao_id": "NPYD-PULSAR-CRUST-01",
                "nuclear_saturation_density_g_cm3": 2.8e14,
                "crustal_shear_modulus_erg_cm3": 1.0e30,
                "breaking_strain_limit": 0.10,
                "total_staked_compaction_capital_quadrillion_usd": 580.0,
                "compaction_yield_apy": 22.4,
                "active_pasta_phases": 4,
                "pasta_phase_vaults": [
                    {
                        "phase_id": "NPYD-PHASE-GNOCCHI-01",
                        "phase_name": "Spherical Nuclei Gnocchi Droplet Vault",
                        "baryon_density_fm3": 0.035,
                        "proton_fraction_y_p": 0.12,
                        "staked_capital_quadrillion_usd": 160.0,
                        "phase_yield_apy": 26.5,
                        "shear_resilience_rating": "AAA-CRUSTAL",
                        "status": "COMPACTION_YIELD_OPTIMAL"
                    },
                    {
                        "phase_id": "NPYD-PHASE-SPAGHETTI-02",
                        "phase_name": "Cylindrical Rod Spaghetti Column Vault",
                        "baryon_density_fm3": 0.055,
                        "proton_fraction_y_p": 0.15,
                        "staked_capital_quadrillion_usd": 150.0,
                        "phase_yield_apy": 23.2,
                        "shear_resilience_rating": "AA-PULSAR",
                        "status": "COMPACTION_YIELD_OPTIMAL"
                    },
                    {
                        "phase_id": "NPYD-PHASE-LASAGNA-03",
                        "phase_name": "Planar Slab Lasagna Sheet Vault",
                        "baryon_density_fm3": 0.085,
                        "proton_fraction_y_p": 0.20,
                        "staked_capital_quadrillion_usd": 140.0,
                        "phase_yield_apy": 20.8,
                        "shear_resilience_rating": "AA-PULSAR",
                        "status": "COMPACTION_YIELD_OPTIMAL"
                    },
                    {
                        "phase_id": "NPYD-PHASE-SWISS-CHEESE-04",
                        "phase_name": "Inverted Bubble Swiss Cheese Void Vault",
                        "baryon_density_fm3": 0.115,
                        "proton_fraction_y_p": 0.25,
                        "staked_capital_quadrillion_usd": 130.0,
                        "phase_yield_apy": 19.1,
                        "shear_resilience_rating": "A-DEGENERATE",
                        "status": "COMPACTION_YIELD_OPTIMAL"
                    }
                ],
                "last_compaction_rebalance_epoch": datetime.now(timezone.utc).isoformat()
            }
            with open(self.ledger_path, "w", encoding="utf-8") as f:
                json.dump(default_data, f, indent=2)

    def _read_ledger(self) -> Dict[str, Any]:
        with open(self.ledger_path, "r", encoding="utf-8") as f:
            return json.load(f)

    def _write_ledger(self, data: Dict[str, Any]) -> None:
        with open(self.ledger_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    def get_dao_summary(self) -> Dict[str, Any]:
        data = self._read_ledger()
        return {
            "dao_id": data.get("dao_id", "NPYD-PULSAR-CRUST-01"),
            "nuclear_saturation_density_g_cm3": data.get("nuclear_saturation_density_g_cm3", 2.8e14),
            "crustal_shear_modulus_erg_cm3": data.get("crustal_shear_modulus_erg_cm3", 1.0e30),
            "total_staked_compaction_capital_quadrillion_usd": data.get("total_staked_compaction_capital_quadrillion_usd", 580.0),
            "compaction_yield_apy": data.get("compaction_yield_apy", 22.4),
            "active_pasta_phases": data.get("active_pasta_phases", len(data.get("pasta_phase_vaults", []))),
            "last_compaction_rebalance_epoch": data.get("last_compaction_rebalance_epoch", datetime.now(timezone.utc).isoformat())
        }

    def list_phases(self) -> List[Dict[str, Any]]:
        data = self._read_ledger()
        return data.get("pasta_phase_vaults", [])

    def stake_compaction_capital(self, phase_id: str, stake_volume_quadrillion_usd: float = 18.0) -> Dict[str, Any]:
        data = self._read_ledger()
        phases = data.get("pasta_phase_vaults", [])
        found = False
        for p in phases:
            if p.get("phase_id") == phase_id:
                p["staked_capital_quadrillion_usd"] = p.get("staked_capital_quadrillion_usd", 100.0) + stake_volume_quadrillion_usd
                p["status"] = "STAKE_POOLED_ACTIVE"
                found = True
                break

        now_str = datetime.now(timezone.utc).isoformat()
        data["last_compaction_rebalance_epoch"] = now_str
        self._write_ledger(data)

        return {
            "stake_id": f"NPYD-STAKE-{int(datetime.now(timezone.utc).timestamp())}",
            "phase_id": phase_id,
            "staked_volume_quadrillion_usd": stake_volume_quadrillion_usd,
            "yield_locked_apy": 24.8,
            "status": "NUCLEAR_PASTA_STAKED_CONFIRMED",
            "timestamp": now_str
        }

nuclear_pasta_dao_service = NuclearPastaDaoService()
