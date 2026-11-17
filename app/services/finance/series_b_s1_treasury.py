"""Series B Growth Engine, SEC Form S-1 Draft Generator & FX Treasury Portal.

Models Series B growth trajectory ($25M raise @ $120M valuation, 142% NRR, 58% Rule of 40),
manages multi-currency global FX treasury reserves, and auto-compiles SEC Regulation S-K Form S-1.
"""

import hashlib
import json
import os
import time
from typing import Any, Dict, List, Optional

LEDGER_PATH = os.path.join(
    os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))),
    "artifacts",
    "finance",
    "series_b_s1_ledger.json",
)


class SeriesBS1TreasuryService:
    def __init__(self, ledger_path: str = LEDGER_PATH):
        self.ledger_path = ledger_path
        os.makedirs(os.path.dirname(self.ledger_path), exist_ok=True)
        self._initialize_ledger()

    def _initialize_ledger(self) -> None:
        if not os.path.exists(self.ledger_path):
            initial_data = {
                "overview": {
                    "current_arr_usd": 14800000,
                    "net_revenue_retention_pct": 142.0,
                    "gross_margin_pct": 82.5,
                    "rule_of_40_score": 58.0,
                    "cac_payback_months": 7.2,
                    "series_b_target_raise_usd": 25000000,
                    "series_b_pre_money_valuation_usd": 95000000,
                    "series_b_post_money_valuation_usd": 120000000,
                    "lead_investor_terms": "Tier-1 Growth Syndicate ($18M Lead Allocation)",
                    "runway_months": 36,
                    "last_updated": int(time.time()),
                },
                "treasury": {
                    "total_reserves_usd_equivalent": 14200000,
                    "fx_hedging_posture": "AUTONOMOUS_DERIVATIVE_COLLAR_ACTIVE",
                    "accounts": [
                        {
                            "account_id": "ACC-USD-JPM-01",
                            "currency": "USD",
                            "balance": 8500000,
                            "balance_usd": 8500000,
                            "custody_bank": "JPMorgan Chase New York",
                            "instrument": "Treasury Money Market Demand (MMDA)",
                            "yield_apy_pct": 5.15,
                        },
                        {
                            "account_id": "ACC-EUR-DB-02",
                            "currency": "EUR",
                            "balance": 3200000,
                            "balance_usd": 3456000,
                            "custody_bank": "Deutsche Bank Frankfurt",
                            "instrument": "Hedged Euribor Euro Deposit (1.08 FX)",
                            "yield_apy_pct": 3.85,
                        },
                        {
                            "account_id": "ACC-GBP-BARC-03",
                            "currency": "GBP",
                            "balance": 1400000,
                            "balance_usd": 1792000,
                            "custody_bank": "Barclays Private Bank London",
                            "instrument": "SONIA Floating Rate Note (1.28 FX)",
                            "yield_apy_pct": 4.90,
                        },
                        {
                            "account_id": "ACC-JPY-MUFG-04",
                            "currency": "JPY",
                            "balance": 280000000,
                            "balance_usd": 1820000,
                            "custody_bank": "MUFG Bank Tokyo",
                            "instrument": "FX Options Forward Collar (153.8 FX)",
                            "yield_apy_pct": 1.25,
                        },
                    ],
                },
                "prospectus_history": [],
            }
            with open(self.ledger_path, "w", encoding="utf-8") as f:
                json.dump(initial_data, f, indent=2)

    def _read_ledger(self) -> Dict[str, Any]:
        with open(self.ledger_path, "r", encoding="utf-8") as f:
            return json.load(f)

    def _write_ledger(self, data: Dict[str, Any]) -> None:
        with open(self.ledger_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    def get_overview(self) -> Dict[str, Any]:
        data = self._read_ledger()
        return data.get("overview", {})

    def get_treasury(self) -> Dict[str, Any]:
        data = self._read_ledger()
        return data.get("treasury", {})

    def generate_s1_prospectus(self, filing_entity: str = "SageAI, Inc.") -> Dict[str, Any]:
        data = self._read_ledger()
        overview = data.get("overview", {})

        now = int(time.time())
        doc_payload = (
            f"SEC:FORM-S1:{filing_entity}:VALUATION:{overview.get('series_b_post_money_valuation_usd')}:{now}"
        )
        edgar_hash = hashlib.sha256(doc_payload.encode("utf-8")).hexdigest()

        sections = [
            {
                "item_code": "ITEM_101",
                "title": "Item 101 - Description of Business",
                "summary": "Autonomous cyber warfare containment, eBPF line-rate microsegmentation, and institutional LP governance platform.",
            },
            {
                "item_code": "ITEM_105",
                "title": "Item 105 - Risk Factors",
                "summary": "Geopolitical state-sponsored cyber warfare escalation, multi-cloud outage contingencies, and LLM zero-day vulnerability threats.",
            },
            {
                "item_code": "ITEM_301",
                "title": "Item 301 - Selected Financial Data",
                "summary": f"$14.8M ARR, 142% Net Revenue Retention, 82.5% Gross Margin, Rule of 40 score 58%.",
            },
            {
                "item_code": "ITEM_303",
                "title": "Item 303 - Management's Discussion and Analysis (MD&A)",
                "summary": "Sustained high-velocity enterprise pipeline expansion and cash-flow breakeven trajectory across global POP regions.",
            },
            {
                "item_code": "ITEM_402",
                "title": "Item 402 - Executive Compensation & DGCL Option Grants",
                "summary": "Delaware General Corporation Law § 141(f) ratified ESOP secondary tender liquidity protocols.",
            },
        ]

        receipt = {
            "prospectus_id": f"SEC-S1-{int(time.time()*1000) % 1000000}",
            "filing_entity": filing_entity,
            "sec_form": "Form S-1 Registration Statement",
            "regulatory_framework": "SEC Regulation S-K & Securities Act of 1933",
            "arr_audited_usd": overview.get("current_arr_usd", 14800000),
            "shares_registered_offering": "Common Stock ($0.0001 Par Value)",
            "edgar_submission_seal": f"EDGAR-{edgar_hash[:32].upper()}",
            "sections_compiled": len(sections),
            "sections": sections,
            "timestamp": now,
            "status": "REGISTRATION_DRAFT_SEALED",
        }

        history = data.get("prospectus_history", [])
        history.insert(0, receipt)
        data["prospectus_history"] = history[:10]

        self._write_ledger(data)
        return receipt


series_b_s1_service = SeriesBS1TreasuryService()
