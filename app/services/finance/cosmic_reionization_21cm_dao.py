import json
import os
import uuid
from datetime import datetime, timezone
from typing import Dict, Any, List

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
LEDGER_PATH = os.path.join(ROOT_DIR, "artifacts", "finance", "cosmic_reionization_21cm_ledger.json")

class CosmicReionization21cmDaoService:
    def __init__(self, ledger_path: str = LEDGER_PATH):
        self.ledger_path = ledger_path
        self._ensure_ledger()

    def _ensure_ledger(self) -> None:
        if not os.path.exists(self.ledger_path):
            os.makedirs(os.path.dirname(self.ledger_path), exist_ok=True)
            default_data = {
                "summary": {
                    "dao_id": "CR21-EPOCH-REIONIZATION-01",
                    "redshift_range_z": "6.0 - 20.0",
                    "spin_temperature_kelvin": 18.2,
                    "cmb_brightness_temp_fluctuation_mk": -150.0,
                    "wouthuysen_field_coupling_factor": 48.5,
                    "bubble_percolation_uv_fraction": 0.88,
                    "total_staked_cosmic_dawn_capital_quadrillion_usd": 660.0,
                    "projected_annualized_yield_percent": 26.4,
                    "status": "COSMIC_DAWN_TOMOGRAPHY_OPTIMAL",
                    "active_reionization_vaults": 4
                },
                "vaults": [
                    {
                        "vault_id": "CR21-VAULT-WOUTHUYSEN-FIELD",
                        "astrophysical_regime": "LYMAN_ALPHA_RADIATIVE_COUPLING",
                        "redshift_slice_z": 15.5,
                        "brightness_temp_mk": -185.0,
                        "staked_capital_quadrillion_usd": 195.0,
                        "apy_percent": 26.8,
                        "status": "SPIN_EXCHANGE_PUMPING_ACCRETING"
                    },
                    {
                        "vault_id": "CR21-VAULT-LYMAN-ALPHA-BACKGROUND",
                        "astrophysical_regime": "POP_III_STELLAR_EMISSION_LINE",
                        "redshift_slice_z": 12.0,
                        "brightness_temp_mk": -145.0,
                        "staked_capital_quadrillion_usd": 175.0,
                        "apy_percent": 27.2,
                        "status": "IONIZATION_FRONT_ADVANCING"
                    },
                    {
                        "vault_id": "CR21-VAULT-BUBBLE-PERCOLATION-UV",
                        "astrophysical_regime": "HII_STRÖMGREN_SPHERE_MERGER",
                        "redshift_slice_z": 8.5,
                        "brightness_temp_mk": -90.0,
                        "staked_capital_quadrillion_usd": 150.0,
                        "apy_percent": 25.5,
                        "status": "TOPOLOGICAL_PERCOLATION_HARVESTING"
                    },
                    {
                        "vault_id": "CR21-VAULT-SPIN-TEMP-COOLING",
                        "astrophysical_regime": "ADIABATIC_HUBBLE_EXPANSION_GAS",
                        "redshift_slice_z": 18.0,
                        "brightness_temp_mk": -220.0,
                        "staked_capital_quadrillion_usd": 140.0,
                        "apy_percent": 26.1,
                        "status": "COLD_IGM_DEEP_ABSORPTION_ACCRETING"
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

    def stake(self, vault_id: str, stake_volume_quadrillion_usd: float = 22.0) -> Dict[str, Any]:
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
                "astrophysical_regime": "DYNAMIC_REIONIZATION_YIELD",
                "redshift_slice_z": 10.0,
                "brightness_temp_mk": -120.0,
                "staked_capital_quadrillion_usd": stake_volume_quadrillion_usd,
                "apy_percent": 26.0,
                "status": "DYNAMIC_COSMIC_DAWN_ACTIVE"
            }
            vaults.append(matched)

        summary = data.setdefault("summary", {})
        summary["total_staked_cosmic_dawn_capital_quadrillion_usd"] = round(
            summary.get("total_staked_cosmic_dawn_capital_quadrillion_usd", 660.0) + stake_volume_quadrillion_usd, 2
        )

        receipt = {
            "stake_id": f"CR21-STAKE-{uuid.uuid4().hex[:8].upper()}",
            "vault_id": vault_id,
            "staked_volume_quadrillion_usd": stake_volume_quadrillion_usd,
            "vault_total_staked_quadrillion_usd": matched["staked_capital_quadrillion_usd"],
            "accrued_reionization_yield_apy": matched["apy_percent"],
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "status": "COSMIC_DAWN_CAPITAL_STAKED"
        }

        data.setdefault("history", []).append(receipt)
        self._write_ledger(data)
        return receipt

cosmic_reionization_service = CosmicReionization21cmDaoService()
