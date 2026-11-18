import json
import os
import uuid
from datetime import datetime, timezone
from typing import Dict, Any, List

LEDGER_PATH = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        "../../../artifacts/finance/kardashev_exchange_ledger.json",
    )
)


class KardashevFuturesExchangeService:
    def __init__(self, ledger_path: str = LEDGER_PATH):
        self.ledger_path = ledger_path

    def _read_ledger(self) -> Dict[str, Any]:
        if not os.path.exists(self.ledger_path):
            return {
                "exchange_id": "kardashev-futures-exchange-01",
                "status": "BASEL_V_ENERGY_DERIVATIVES_TRADING_ACTIVE",
                "regulatory_treaty": "Basel V Inter-Stellar Kardashev Energy Accord",
                "total_open_interest_usd": 64500000000.0,
                "cleared_daily_volume_usd": 18200000000.0,
                "notional_energy_underwritten_petawatt_hours": 1420.0,
                "sol_flux_beaming_collateral_ratio_pct": 152.8,
                "participating_sovereign_trading_desks": 32,
                "systemic_clearing_liquidity_usd": 42000000000.0,
                "last_clearing_settlement_timestamp": datetime.now(timezone.utc).isoformat(),
                "contracts": [],
                "trade_events": [],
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
            "exchange_id": data.get("exchange_id", "kardashev-futures-exchange-01"),
            "status": data.get(
                "status", "BASEL_V_ENERGY_DERIVATIVES_TRADING_ACTIVE"
            ),
            "regulatory_treaty": data.get(
                "regulatory_treaty",
                "Basel V Inter-Stellar Kardashev Energy Accord",
            ),
            "total_open_interest_usd": data.get(
                "total_open_interest_usd", 64500000000.0
            ),
            "cleared_daily_volume_usd": data.get(
                "cleared_daily_volume_usd", 18200000000.0
            ),
            "notional_energy_underwritten_petawatt_hours": data.get(
                "notional_energy_underwritten_petawatt_hours", 1420.0
            ),
            "sol_flux_beaming_collateral_ratio_pct": data.get(
                "sol_flux_beaming_collateral_ratio_pct", 152.8
            ),
            "participating_sovereign_trading_desks": data.get(
                "participating_sovereign_trading_desks", 32
            ),
            "systemic_clearing_liquidity_usd": data.get(
                "systemic_clearing_liquidity_usd", 42000000000.0
            ),
            "last_clearing_settlement_timestamp": data.get(
                "last_clearing_settlement_timestamp",
                datetime.now(timezone.utc).isoformat(),
            ),
            "contracts_count": len(data.get("contracts", [])),
            "recent_trades": data.get("trade_events", [])[-5:],
        }

    def list_contracts(self) -> List[Dict[str, Any]]:
        data = self._read_ledger()
        return data.get("contracts", [])

    def clear_trade(
        self,
        contract_id: str = "kex-contract-dyson-01",
        contracts_count: int = 1500,
    ) -> Dict[str, Any]:
        data = self._read_ledger()
        contracts = data.get("contracts", [])
        matched = next(
            (c for c in contracts if c.get("contract_id") == contract_id), None
        )
        symbol = matched.get("symbol") if matched else "DYS-140G-PWH"
        name = (
            matched.get("name")
            if matched
            else "Dyson 140 GHz Microwave Spot PWh"
        )
        price_per_mwh = (
            matched.get("price_per_mwh_usd", 48.5) if matched else 48.5
        )

        trade_id = f"kex-trade-{uuid.uuid4().hex[:8]}"
        timestamp = datetime.now(timezone.utc).isoformat()
        cleared_pwh = (int(contracts_count) * 10000.0) / 1000000.0  # 15.0 PWh
        settlement_usd = cleared_pwh * 1000000000.0 * (price_per_mwh / 1000.0)

        receipt = {
            "trade_id": trade_id,
            "contract_id": contract_id,
            "symbol": symbol,
            "contract_name": name,
            "contracts_cleared": int(contracts_count),
            "cleared_pwh": float(cleared_pwh),
            "settlement_usd": float(settlement_usd),
            "margin_locked_usd": float(settlement_usd * 0.15),
            "counterparty": "Global Planetary Grid Syndicate",
            "timestamp": timestamp,
            "status": "KARDASHEV_TRADE_CLEARED",
            "success": True,
        }

        data["cleared_daily_volume_usd"] = (
            data.get("cleared_daily_volume_usd", 18200000000.0)
            + float(settlement_usd)
        )
        data["last_clearing_settlement_timestamp"] = timestamp
        if "trade_events" not in data:
            data["trade_events"] = []
        data["trade_events"].append(receipt)
        self._write_ledger(data)
        return receipt
