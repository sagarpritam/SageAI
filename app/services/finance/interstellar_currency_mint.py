import json
import os
import uuid
from datetime import datetime, timezone
from typing import Dict, Any, List

LEDGER_PATH = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        "../../../artifacts/finance/interstellar_reserve_currency_ledger.json",
    )
)


class InterstellarCurrencyMintService:
    def __init__(self, ledger_path: str = LEDGER_PATH):
        self.ledger_path = ledger_path

    def _read_ledger(self) -> Dict[str, Any]:
        if not os.path.exists(self.ledger_path):
            return {
                "mint_id": "isrc-algorithmic-mint-01",
                "status": "ENERGY_BACKED_ISRC_STANDARD_ACTIVE",
                "monetary_standard": "Basel IV Solar Flux Kilowatt-Hour Accord (1 ISRC = 100 MWh)",
                "total_circulating_isrc": 580000000.0,
                "circulating_valuation_usd": 29000000000.0,
                "backing_thermal_energy_petajoules": 208800.0,
                "sol_flux_beaming_reserve_gw": 58000.0,
                "interplanetary_clearing_liquidity_usd": 12500000000.0,
                "algorithmic_peg_deviation_pct": 0.0002,
                "participating_central_syndicate_banks": 24,
                "last_minting_settlement_timestamp": datetime.now(timezone.utc).isoformat(),
                "reserves": [],
                "mint_events": [],
            }
        with open(self.ledger_path, "r", encoding="utf-8") as f:
            return json.load(f)

    def _write_ledger(self, data: Dict[str, Any]) -> None:
        os.makedirs(os.path.dirname(self.ledger_path), exist_ok=True)
        with open(self.ledger_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    def get_summary(self) -> Dict[str, Any]:
        data = self._read_ledger()
        return {
            "mint_id": data.get("mint_id", "isrc-algorithmic-mint-01"),
            "status": data.get("status", "ENERGY_BACKED_ISRC_STANDARD_ACTIVE"),
            "monetary_standard": data.get(
                "monetary_standard",
                "Basel IV Solar Flux Kilowatt-Hour Accord (1 ISRC = 100 MWh)",
            ),
            "total_circulating_isrc": data.get("total_circulating_isrc", 580000000.0),
            "circulating_valuation_usd": data.get(
                "circulating_valuation_usd", 29000000000.0
            ),
            "backing_thermal_energy_petajoules": data.get(
                "backing_thermal_energy_petajoules", 208800.0
            ),
            "sol_flux_beaming_reserve_gw": data.get(
                "sol_flux_beaming_reserve_gw", 58000.0
            ),
            "interplanetary_clearing_liquidity_usd": data.get(
                "interplanetary_clearing_liquidity_usd", 12500000000.0
            ),
            "algorithmic_peg_deviation_pct": data.get(
                "algorithmic_peg_deviation_pct", 0.0002
            ),
            "participating_central_syndicate_banks": data.get(
                "participating_central_syndicate_banks", 24
            ),
            "last_minting_settlement_timestamp": data.get(
                "last_minting_settlement_timestamp",
                datetime.now(timezone.utc).isoformat(),
            ),
            "reserves_count": len(data.get("reserves", [])),
            "recent_mints": data.get("mint_events", [])[-5:],
        }

    def list_reserves(self) -> List[Dict[str, Any]]:
        data = self._read_ledger()
        return data.get("reserves", [])

    def mint_currency(
        self,
        vault_id: str = "isrc-vault-sol-01",
        amount_isrc: float = 5000000.0,
    ) -> Dict[str, Any]:
        data = self._read_ledger()
        reserves = data.get("reserves", [])
        matched = next((r for r in reserves if r.get("vault_id") == vault_id), None)
        vault_name = (
            matched.get("name") if matched else "Sol-Dyson Sovereign Energy Depository"
        )

        mint_id = f"mint-tx-{uuid.uuid4().hex[:8]}"
        timestamp = datetime.now(timezone.utc).isoformat()
        energy_mwh = float(amount_isrc) * 100.0
        value_usd = float(amount_isrc) * 50.0

        receipt = {
            "mint_id": mint_id,
            "vault_id": vault_id,
            "vault_name": vault_name,
            "minted_isrc": float(amount_isrc),
            "energy_allocated_mwh": float(energy_mwh),
            "settlement_usd": float(value_usd),
            "peg_ratio": 50.0,
            "timestamp": timestamp,
            "status": "ISRC_CURRENCY_MINTED",
            "success": True,
        }

        data["total_circulating_isrc"] = (
            data.get("total_circulating_isrc", 580000000.0) + float(amount_isrc)
        )
        data["circulating_valuation_usd"] = (
            data.get("circulating_valuation_usd", 29000000000.0) + float(value_usd)
        )
        data["last_minting_settlement_timestamp"] = timestamp
        if "mint_events" not in data:
            data["mint_events"] = []
        data["mint_events"].append(receipt)
        self._write_ledger(data)
        return receipt
