import json
import os
import uuid
from datetime import datetime, timezone
from typing import Dict, Any, List

LEDGER_PATH = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        "../../../artifacts/finance/intergalactic_reserve_ledger.json",
    )
)


class IntergalacticReserveService:
    def __init__(self, ledger_path: str = LEDGER_PATH):
        self.ledger_path = ledger_path

    def _read_ledger(self) -> Dict[str, Any]:
        if not os.path.exists(self.ledger_path):
            return {
                "reserve_clearinghouse_id": "ir-clearinghouse-basel6-01",
                "status": "BASEL_VI_INTERGALACTIC_CLEARING_ACTIVE",
                "regulatory_framework": "Basel VI Intergalactic Multi-Stellar Accord",
                "total_underwritten_liquidity_usd": 240000000000.0,
                "daily_cleared_volume_usd": 54200000000.0,
                "multi_stellar_collateral_ratio_pct": 184.6,
                "participating_stellar_empires": 18,
                "sovereign_intergalactic_reserve_tokens": 1200000000.0,
                "relativistic_time_dilation_hedging_alpha": 0.0042,
                "last_intergalactic_settlement_timestamp": datetime.now(timezone.utc).isoformat(),
                "pools": [],
                "settlement_events": [],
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
            "reserve_clearinghouse_id": data.get("reserve_clearinghouse_id", "ir-clearinghouse-basel6-01"),
            "status": data.get("status", "BASEL_VI_INTERGALACTIC_CLEARING_ACTIVE"),
            "regulatory_framework": data.get(
                "regulatory_framework",
                "Basel VI Intergalactic Multi-Stellar Accord",
            ),
            "total_underwritten_liquidity_usd": data.get("total_underwritten_liquidity_usd", 240000000000.0),
            "daily_cleared_volume_usd": data.get("daily_cleared_volume_usd", 54200000000.0),
            "multi_stellar_collateral_ratio_pct": data.get("multi_stellar_collateral_ratio_pct", 184.6),
            "participating_stellar_empires": data.get("participating_stellar_empires", 18),
            "sovereign_intergalactic_reserve_tokens": data.get("sovereign_intergalactic_reserve_tokens", 1200000000.0),
            "relativistic_time_dilation_hedging_alpha": data.get("relativistic_time_dilation_hedging_alpha", 0.0042),
            "last_intergalactic_settlement_timestamp": data.get(
                "last_intergalactic_settlement_timestamp",
                datetime.now(timezone.utc).isoformat(),
            ),
            "pools_count": len(data.get("pools", [])),
            "recent_settlements": data.get("settlement_events", [])[-5:],
        }

    def list_pools(self) -> List[Dict[str, Any]]:
        data = self._read_ledger()
        return data.get("pools", [])

    def clear_intergalactic_settlement(
        self,
        pool_id: str = "pool-sol-alpha-centauri-01",
        settlement_usd: float = 5000000000.0,
    ) -> Dict[str, Any]:
        data = self._read_ledger()
        pools = data.get("pools", [])
        matched = next((p for p in pools if p.get("pool_id") == pool_id), None)
        pool_name = matched.get("name") if matched else "Sol-Alpha Centauri Relativistic Settlement Pool"
        counterparty = matched.get("counterparty") if matched else "Rigil Kentaurus Sovereign Treasury"
        tenor_years = matched.get("settlement_tenor_years", 4.37) if matched else 4.37

        settlement_id = f"ir-settle-{uuid.uuid4().hex[:8]}"
        timestamp = datetime.now(timezone.utc).isoformat()
        minted_tokens = float(settlement_usd) / 200.0  # $200 per reserve token
        collateral_locked = float(settlement_usd) * 1.846

        receipt = {
            "settlement_id": settlement_id,
            "pool_id": pool_id,
            "pool_name": pool_name,
            "counterparty": counterparty,
            "settlement_usd": float(settlement_usd),
            "minted_reserve_tokens": float(minted_tokens),
            "collateral_locked_usd": float(collateral_locked),
            "tenor_years": float(tenor_years),
            "dilation_hedge_alpha": 0.0042,
            "timestamp": timestamp,
            "status": "INTERGALACTIC_SETTLEMENT_CLEARED",
            "success": True,
        }

        data["daily_cleared_volume_usd"] = (
            data.get("daily_cleared_volume_usd", 54200000000.0) + float(settlement_usd)
        )
        data["last_intergalactic_settlement_timestamp"] = timestamp
        if "settlement_events" not in data:
            data["settlement_events"] = []
        data["settlement_events"].append(receipt)
        self._write_ledger(data)
        return receipt
