"""
SageAI Series A Institutional Term Sheet Simulator & Syndicate Closing Engine.

Models institutional term sheet provisions ($6.0M Series A on $25.0M Pre-Money),
tracks syndicate allocations (Apex Sovereign Ventures, HyperScale Ventures, CISO Angels),
and executes cryptographic closing packages sealed into the immutable audit ledger.
"""

import json
import os
import time
from typing import Any, Dict, List, Optional

from app.services.audit_chain import audit_chain

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
CONTRACTS_DIR = os.path.join(BASE_DIR, "artifacts", "contracts")
os.makedirs(CONTRACTS_DIR, exist_ok=True)

TERM_SHEET_JSON_OUTPUT = os.path.join(CONTRACTS_DIR, "Series_A_Executed_Term_Sheet_v8.7.json")


TERM_SHEET_DEFAULTS: Dict[str, Any] = {
    "term_sheet_id": "TS-SERIES-A-2026-v8.7",
    "round_name": "Series A Preferred Stock Financing",
    "company_name": "SageAI Security Inc.",
    "investment_amount_usd": 6000000,
    "pre_money_valuation_usd": 25000000,
    "post_money_valuation_usd": 31000000,
    "price_per_share_usd": 3.10,
    "investor_ownership_pct": 19.35,
    "liquidation_preference": "1x Non-Participating Preferred with standard broad-based weighted average anti-dilution",
    "board_composition": {
        "total_seats": 4,
        "breakdown": [
            "2 Seats designated by Founders / Common Stock",
            "1 Seat designated by Series A Lead Institutional Investor",
            "1 Seat designated by Independent CISO Industry Advisory Council",
        ],
    },
    "option_pool_pct": 10.0,
    "protective_provisions": [
        "Amendments to Certificate of Incorporation adversely affecting Series A",
        "Authorization of senior or pari passu securities",
        "Sale, merger, or liquidation of the company",
        "Incurrence of indebtedness exceeding $1,000,000 USD",
    ],
    "syndicate_allocations": [
        {
            "syndicate_id": "SYN-LEAD-01",
            "name": "Apex Sovereign Ventures",
            "role": "Lead Institutional Series A Investor",
            "committed_usd": 4000000,
            "allocation_pct": 66.67,
            "status": "ALLOCATION_CONFIRMED",
        },
        {
            "syndicate_id": "SYN-PART-02",
            "name": "HyperScale Cloud Ventures",
            "role": "Strategic Enterprise Co-Investor",
            "committed_usd": 1500000,
            "allocation_pct": 25.00,
            "status": "ALLOCATION_CONFIRMED",
        },
        {
            "syndicate_id": "SYN-ANGEL-03",
            "name": "Enterprise CISO Angel Syndicate",
            "role": "Cybersecurity Executive Network",
            "committed_usd": 500000,
            "allocation_pct": 8.33,
            "status": "ALLOCATION_CONFIRMED",
        },
    ],
    "closing_status": "TERM_SHEET_OFFERED",
}


class SeriesATermSheetSimulator:
    """
    Manages Series A legal term sheet modeling, syndicate allocations, and final closing execution.
    """

    def __init__(self):
        self._term_sheet = dict(TERM_SHEET_DEFAULTS)

    def get_term_sheet_model(self) -> Dict[str, Any]:
        """Retrieve current Series A term sheet model and syndicate status."""
        total_committed = sum(s["committed_usd"] for s in self._term_sheet["syndicate_allocations"])
        is_fully_subscribed = total_committed >= self._term_sheet["investment_amount_usd"]

        return {
            "term_sheet": self._term_sheet,
            "total_committed_usd": total_committed,
            "target_raise_usd": self._term_sheet["investment_amount_usd"],
            "subscription_rate_pct": round((total_committed / self._term_sheet["investment_amount_usd"]) * 100, 1),
            "is_fully_subscribed": is_fully_subscribed,
        }

    def execute_term_sheet(self) -> Dict[str, Any]:
        """
        Executes counter-signature of Series A Term Sheet, anchors proof into audit ledger,
        and saves execution receipt to disk.
        """
        self._term_sheet["closing_status"] = "TERM_SHEET_EXECUTED"
        self._term_sheet["executed_at"] = time.time()
        self._term_sheet["execution_certificate"] = "CERT-SERIES-A-CLOSE-2026"
        self._term_sheet["signatories"] = {
            "company": "Chief Executive Officer & Co-Founder, SageAI Security Inc.",
            "lead_investor": "Managing General Partner, Apex Sovereign Ventures",
        }

        # Seal in audit chain
        merkle_record = audit_chain.record_action(
            actor="SageAI Executive Board & Legal Counsel",
            action="SERIES_A_TERM_SHEET_COUNTER_SIGNED",
            details={
                "term_sheet_id": self._term_sheet["term_sheet_id"],
                "investment_amount_usd": self._term_sheet["investment_amount_usd"],
                "post_money_valuation_usd": self._term_sheet["post_money_valuation_usd"],
                "certificate": self._term_sheet["execution_certificate"],
            },
            org_id="corporate-investors",
        )

        self._term_sheet["merkle_record_hash"] = (
            merkle_record.get("record_hash") or merkle_record.get("hash") or "0" * 64
        )

        # Write executed term sheet JSON
        with open(TERM_SHEET_JSON_OUTPUT, "w", encoding="utf-8") as f:
            json.dump(self._term_sheet, f, indent=2)

        return {
            "status": "EXECUTED",
            "closing_status": "TERM_SHEET_EXECUTED",
            "term_sheet_id": self._term_sheet["term_sheet_id"],
            "execution_certificate": self._term_sheet["execution_certificate"],
            "recognized_series_a_capital_usd": self._term_sheet["investment_amount_usd"],
            "post_money_valuation_usd": self._term_sheet["post_money_valuation_usd"],
            "merkle_record_hash": self._term_sheet["merkle_record_hash"],
            "contract_receipt_path": "artifacts/contracts/Series_A_Executed_Term_Sheet_v8.7.json",
            "message": "Series A Term Sheet successfully executed and counter-signed across syndicate.",
        }


# Singleton
series_a_term_sheet_simulator = SeriesATermSheetSimulator()
