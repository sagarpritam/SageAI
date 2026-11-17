"""
Unit tests for Programmatic Share Buyback, Treasury Liquidity Yield & Capital Return Optimization Engine
"""

import pytest
from app.services.finance.programmatic_share_buyback import share_buyback_service


def test_share_buyback_summary():
    summary = share_buyback_service.get_summary()
    assert isinstance(summary, dict)
    assert summary.get("total_authorized_buyback_usd", 0) >= 10000000.0
    assert summary.get("shares_retired_count", 0) > 100000
    assert "SAFE_HARBOR" in summary.get("sec_rule_10b18_status", "")


def test_share_buyback_orders():
    orders = share_buyback_service.get_orders()
    assert isinstance(orders, list)
    assert len(orders) >= 3
    first = orders[0]
    assert "order_id" in first
    assert "tranche_name" in first
    assert "authorized_amount_usd" in first
    assert "SEC-10b-18" in first.get("algorithm", "")


def test_share_buyback_execute_tranche():
    receipt = share_buyback_service.execute_tranche(order_id="bb-ord-03", amount_usd=1500000.0)
    assert receipt["order_id"] == "bb-ord-03"
    assert receipt["status"] == "SETTLED_SHARES_CANCELLED"
    assert receipt["sec_rule_10b18_compliant"] is True
    assert "shares_repurchased" in receipt
    assert "shares_cancelled_ledger_seal" in receipt
