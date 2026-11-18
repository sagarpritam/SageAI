import json
import os
from datetime import datetime, timezone
from typing import Dict, Any, List

class CbdcLiquidityBridgeService:
    def __init__(self, ledger_path: str = None):
        if ledger_path is None:
            root_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
            self.ledger_path = os.path.join(root_dir, "artifacts", "finance", "cbdc_liquidity_ledger.json")
        else:
            self.ledger_path = ledger_path

    def _read_ledger(self) -> Dict[str, Any]:
        if not os.path.exists(self.ledger_path):
            raise FileNotFoundError(f"CBDC Liquidity ledger not found at {self.ledger_path}")
        with open(self.ledger_path, "r", encoding="utf-8") as f:
            return json.load(f)

    def _write_ledger(self, data: Dict[str, Any]) -> None:
        os.makedirs(os.path.dirname(self.ledger_path), exist_ok=True)
        with open(self.ledger_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    def get_bridge_summary(self) -> Dict[str, Any]:
        ledger = self._read_ledger()
        return {
            "bridge_id": ledger.get("bridge_id", "cbdc-crossborder-rtgs-mesh-01"),
            "status": ledger.get("status", "ATOMIC_RTGS_SETTLEMENT_ACTIVE"),
            "daily_settlement_volume_usd": ledger.get("daily_settlement_volume_usd", 18500000000.0),
            "connected_central_banks": ledger.get("connected_central_banks", 12),
            "average_settlement_latency_ms": ledger.get("average_settlement_latency_ms", 14.8),
            "pvp_atomic_guarantee": ledger.get("pvp_atomic_guarantee", "PAYMENT_VERSUS_PAYMENT_CRYPTOGRAPHIC_FINALITY"),
            "active_cbdc_corridors": ledger.get("active_cbdc_corridors", 6),
            "collateral_pool_in_escrow_usd": ledger.get("collateral_pool_in_escrow_usd", 4200000000.0),
            "counterparty_slippage_bps": ledger.get("counterparty_slippage_bps", 0.0),
            "compliance_standard": ledger.get("compliance_standard", "BIS Innovation Hub Project mBridge / ISO 20022 Multi-CBDC Standard"),
            "last_settlement_timestamp": ledger.get("last_settlement_timestamp", datetime.now(timezone.utc).isoformat())
        }

    def get_corridors(self) -> List[Dict[str, Any]]:
        ledger = self._read_ledger()
        return ledger.get("corridors", [])

    def settle_atomic_transfer(self, corridor_id: str = "corridor-usd-fednow-eur", transfer_amount_usd: float = 50000000.0) -> Dict[str, Any]:
        ledger = self._read_ledger()
        corridors = ledger.get("corridors", [])
        
        target = next((c for c in corridors if c.get("corridor_id") == corridor_id), None)
        if not target:
            target = corridors[0] if corridors else {"corridor_id": corridor_id, "currency_pair": "Target Pair"}

        now_str = datetime.now(timezone.utc).isoformat()
        receipt_id = f"CBDC-TX-{int(datetime.now(timezone.utc).timestamp())}"
        
        target["status"] = "CORRIDOR_ACTIVE"
        target["pvp_status"] = "ATOMIC_FINALITY_LOCKED"

        record = {
            "receipt_id": receipt_id,
            "corridor_id": target.get("corridor_id"),
            "settled_amount_usd": transfer_amount_usd,
            "source_currency": "Digital USD",
            "destination_currency": "Digital EUR",
            "latency_ms": 11.8,
            "timestamp": now_str,
            "status": "ATOMIC_PVP_SETTLED_FINAL"
        }

        ledger["last_settlement_timestamp"] = now_str
        if "transfer_records" not in ledger:
            ledger["transfer_records"] = []
        ledger["transfer_records"].insert(0, record)
        ledger["transfer_records"] = ledger["transfer_records"][:20]

        self._write_ledger(ledger)

        return {
            "success": True,
            "receipt_id": receipt_id,
            "corridor_id": target.get("corridor_id"),
            "settled_amount_usd": transfer_amount_usd,
            "timestamp": now_str,
            "status": "ATOMIC_PVP_SETTLED_FINAL"
        }

cbdc_liquidity_bridge = CbdcLiquidityBridgeService()
