import json
import os
import uuid
from datetime import datetime, timezone
from typing import Dict, Any, List

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
LEDGER_PATH = os.path.join(ROOT_DIR, "artifacts", "finance", "baryon_asymmetry_dao_ledger.json")

class BaryonAsymmetryDaoService:
    def __init__(self, ledger_path: str = LEDGER_PATH):
        self.ledger_path = ledger_path
        self._ensure_ledger()

    def _ensure_ledger(self) -> None:
        if not os.path.exists(self.ledger_path):
            os.makedirs(os.path.dirname(self.ledger_path), exist_ok=True)
            default_data = {
                "summary": {
                    "dao_id": "BAID-PRIMORDIAL-LEPTOGENESIS-01",
                    "baryon_to_photon_ratio_eta_b": 6.1e-10,
                    "tensor_to_scalar_ratio_r": 0.028,
                    "inflationary_energy_scale_gev": 1.0e16,
                    "sakharov_conditions_verified": True,
                    "electroweak_sphaleron_rate_per_sec": 3.4e21,
                    "total_staked_inflationary_capital_quadrillion_usd": 620.0,
                    "projected_annualized_yield_percent": 24.8,
                    "status": "COSMIC_LEPTOGENESIS_DAO_OPTIMAL",
                    "active_baryogenesis_vaults": 4
                },
                "vaults": [
                    {
                        "vault_id": "BAID-VAULT-THERMAL-LEPTOGENESIS",
                        "mechanism": "HEAVY_RIGHT_HANDED_MAJORANA_DECAY",
                        "mass_scale_gev": 1.0e10,
                        "cp_violation_epsilon": 1.2e-6,
                        "staked_capital_quadrillion_usd": 185.0,
                        "apy_percent": 24.2,
                        "status": "OUT_OF_EQUILIBRIUM_DECAY_ACCRETING"
                    },
                    {
                        "vault_id": "BAID-VAULT-AFFLECK-DINE-CONDENSATE",
                        "mechanism": "SUPERSYMMETRIC_FLAT_DIRECTION_CONDENSATE",
                        "mass_scale_gev": 1.0e14,
                        "cp_violation_epsilon": 4.5e-5,
                        "staked_capital_quadrillion_usd": 155.0,
                        "apy_percent": 25.6,
                        "status": "B_BALL_COHERENT_OSCILLATION_ACCRETING"
                    },
                    {
                        "vault_id": "BAID-VAULT-ELECTROWEAK-SPHALERON",
                        "mechanism": "CHIRAL_ANOMALY_B_PLUS_L_VIOLATION",
                        "mass_scale_gev": 2.4e2,
                        "cp_violation_epsilon": 8.9e-7,
                        "staked_capital_quadrillion_usd": 140.0,
                        "apy_percent": 23.8,
                        "status": "SPHALERON_TRANSITION_HARVESTING"
                    },
                    {
                        "vault_id": "BAID-VAULT-AXION-INFLATON-COUPLING",
                        "mechanism": "CHERN_SIMONS_FERMION_PRODUCTION",
                        "mass_scale_gev": 1.0e16,
                        "cp_violation_epsilon": 2.1e-4,
                        "staked_capital_quadrillion_usd": 140.0,
                        "apy_percent": 25.8,
                        "status": "PARITY_VIOLATING_GAUGE_EXCITATION"
                    }
                ],
                "history": []
            }
            with open(self.ledger_path, "w", encoding="utf-8") as f:
                json.dump(default_data, f, indent=2)

    def _read_ledger(self) -> Dict[str, Any]:
        with open(self.ledger_path, "r", encoding="utf-8") as f:
            return json.load(f)

    def _write_ledger(self, data: Dict[str, Any]) -> None:
        with open(self.ledger_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    def get_summary(self) -> Dict[str, Any]:
        data = self._read_ledger()
        return data.get("summary", {})

    def get_vaults(self) -> List[Dict[str, Any]]:
        data = self._read_ledger()
        return data.get("vaults", [])

    def stake(self, vault_id: str, stake_volume_quadrillion_usd: float = 20.0) -> Dict[str, Any]:
        data = self._read_ledger()
        vaults = data.get("vaults", [])
        matched = None
        for v in vaults:
            if v["vault_id"] == vault_id:
                v["staked_capital_quadrillion_usd"] = round(v["staked_capital_quadrillion_usd"] + stake_volume_quadrillion_usd, 2)
                matched = v
                break

        if not matched:
            matched = {
                "vault_id": vault_id,
                "mechanism": "DYNAMIC_BARYOGENESIS_YIELD",
                "mass_scale_gev": 1.0e12,
                "cp_violation_epsilon": 1.0e-5,
                "staked_capital_quadrillion_usd": stake_volume_quadrillion_usd,
                "apy_percent": 24.5,
                "status": "DYNAMIC_ACCRETION_ACTIVE"
            }
            vaults.append(matched)

        summary = data.setdefault("summary", {})
        summary["total_staked_inflationary_capital_quadrillion_usd"] = round(
            summary.get("total_staked_inflationary_capital_quadrillion_usd", 620.0) + stake_volume_quadrillion_usd, 2
        )

        receipt = {
            "stake_id": f"BAID-STAKE-{uuid.uuid4().hex[:8].upper()}",
            "vault_id": vault_id,
            "staked_volume_quadrillion_usd": stake_volume_quadrillion_usd,
            "vault_total_staked_quadrillion_usd": matched["staked_capital_quadrillion_usd"],
            "accrued_inflationary_yield_apy": matched["apy_percent"],
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "status": "INFLATIONARY_CAPITAL_STAKED"
        }

        data.setdefault("history", []).append(receipt)
        self._write_ledger(data)
        return receipt

baryon_asymmetry_service = BaryonAsymmetryDaoService()
