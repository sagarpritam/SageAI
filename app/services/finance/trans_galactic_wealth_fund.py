import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional


class TransGalacticWealthFundService:
    def __init__(self, ledger_path: Optional[Path] = None):
        if ledger_path is None:
            self.ledger_path = (
                Path(__file__).resolve().parent.parent.parent.parent
                / "artifacts"
                / "finance"
                / "trans_galactic_wealth_fund_ledger.json"
            )
        else:
            self.ledger_path = Path(ledger_path)

        self._ensure_ledger()

    def _ensure_ledger(self) -> None:
        if not self.ledger_path.exists():
            default_state = {
                "fund_id": "TGWF-RESERVE-SOV-01",
                "aum_quadrillion_usd": 45.8,
                "sovereign_governance": "Intergalactic Monetary Union (IMU)",
                "relativistic_arbitrage_yield_apy": 14.85,
                "time_dilation_hedging_ratio": 1.95,
                "multiverse_synthetic_reserves_pct": 38.4,
                "active_sovereign_tranches": 4,
                "last_rebalance_timestamp": datetime.now(timezone.utc).isoformat(),
                "sovereign_tranches": [
                    {
                        "tranche_id": "TGWF-CORE-01",
                        "tranche_name": "Galactic Core High-Spin Energy Debentures",
                        "allocation_quadrillion_usd": 16.5,
                        "relativistic_beta": 0.45,
                        "yield_apy": 16.2,
                        "jurisdiction": "Sagittarius Central Clearinghouse",
                        "status": "ACTIVE_ACCRETING",
                    },
                    {
                        "tranche_id": "TGWF-ORION-02",
                        "tranche_name": "Orion-Cygnus Compute Infrastructure Bonds",
                        "allocation_quadrillion_usd": 12.8,
                        "relativistic_beta": 0.62,
                        "yield_apy": 13.9,
                        "jurisdiction": "Sol-Centauri Accord",
                        "status": "ACTIVE_ACCRETING",
                    },
                    {
                        "tranche_id": "TGWF-WORM-03",
                        "tranche_name": "Traversable Wormhole Transit Securitization",
                        "allocation_quadrillion_usd": 9.5,
                        "relativistic_beta": 0.88,
                        "yield_apy": 15.4,
                        "jurisdiction": "Basel VI Multi-Stellar Registry",
                        "status": "ACTIVE_ACCRETING",
                    },
                    {
                        "tranche_id": "TGWF-ENTROPY-04",
                        "tranche_name": "Multiverse Thermodynamic Entropy Notes",
                        "allocation_quadrillion_usd": 7.0,
                        "relativistic_beta": 0.31,
                        "yield_apy": 12.8,
                        "jurisdiction": "Kardashev Basel VII S-DAO",
                        "status": "ACTIVE_ACCRETING",
                    },
                ],
                "rebalance_ledger": [],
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

    def get_fund_summary(self) -> Dict[str, Any]:
        data = self._read_ledger()
        return {
            "fund_id": data.get("fund_id", "TGWF-RESERVE-SOV-01"),
            "aum_quadrillion_usd": data.get("aum_quadrillion_usd", 45.8),
            "sovereign_governance": data.get("sovereign_governance", "Intergalactic Monetary Union (IMU)"),
            "relativistic_arbitrage_yield_apy": data.get("relativistic_arbitrage_yield_apy", 14.85),
            "time_dilation_hedging_ratio": data.get("time_dilation_hedging_ratio", 1.95),
            "multiverse_synthetic_reserves_pct": data.get("multiverse_synthetic_reserves_pct", 38.4),
            "active_sovereign_tranches": len(data.get("sovereign_tranches", [])),
            "last_rebalance_timestamp": data.get("last_rebalance_timestamp"),
        }

    def get_sovereign_tranches(self) -> List[Dict[str, Any]]:
        data = self._read_ledger()
        return data.get("sovereign_tranches", [])

    def rebalance_sovereign_tranche(
        self, target_tranche_id: str, rebalance_capital_quadrillion_usd: float
    ) -> Dict[str, Any]:
        data = self._read_ledger()
        tranches = data.get("sovereign_tranches", [])
        target_tranche = next((t for t in tranches if t["tranche_id"] == target_tranche_id), None)

        if not target_tranche:
            raise ValueError(f"Sovereign tranche {target_tranche_id} not found in Trans-Galactic Fund registry.")

        if rebalance_capital_quadrillion_usd <= 0:
            raise ValueError("Rebalance capital must be greater than 0 quadrillion USD.")

        # Update tranche allocation and fund AUM
        new_alloc = round(target_tranche.get("allocation_quadrillion_usd", 10.0) + rebalance_capital_quadrillion_usd, 3)
        target_tranche["allocation_quadrillion_usd"] = new_alloc

        new_aum = round(data.get("aum_quadrillion_usd", 45.8) + rebalance_capital_quadrillion_usd, 3)
        data["aum_quadrillion_usd"] = new_aum

        timestamp = datetime.now(timezone.utc).isoformat()
        data["last_rebalance_timestamp"] = timestamp

        rebalance_id = f"REB-TGWF-{len(data.get('rebalance_ledger', [])) + 101}"
        receipt = {
            "rebalance_id": rebalance_id,
            "target_tranche_id": target_tranche_id,
            "rebalance_capital_quadrillion_usd": float(rebalance_capital_quadrillion_usd),
            "target_arbitrage_yield_apy": target_tranche.get("yield_apy", 15.0),
            "resulting_aum_quadrillion_usd": new_aum,
            "status": "EXECUTED_CONFIRMED",
            "timestamp": timestamp,
        }

        history = data.get("rebalance_ledger", [])
        history.append(receipt)
        data["rebalance_ledger"] = history[-50:]

        self._write_ledger(data)
        return receipt
