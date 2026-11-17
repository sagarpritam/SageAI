"""
Unit tests for Decentralized Sovereign Enterprise Bond Syndicate, Smart Debt Issuance & Yield Curve Engine
"""

import pytest
from app.services.finance.sovereign_bond_syndicate import sovereign_bond_service


def test_sovereign_bond_portfolio():
    portfolio = sovereign_bond_service.get_portfolio()
    assert isinstance(portfolio, dict)
    assert portfolio.get("total_debt_authorized_usd", 0) >= 25000000.0
    assert portfolio.get("credit_rating", "").startswith("AAA")
    assert portfolio.get("dscr_ratio", 0) >= 4.0
    assert portfolio.get("covenant_compliance_status") == "FULL_COMPLIANCE"


def test_sovereign_bond_tranches():
    tranches = sovereign_bond_service.get_tranches()
    assert isinstance(tranches, list)
    assert len(tranches) >= 3
    first = tranches[0]
    assert "tranche_id" in first
    assert "note_name" in first
    assert "coupon_rate_pct" in first
    assert "investor_syndicate" in first


def test_sovereign_bond_issue_tranche():
    receipt = sovereign_bond_service.issue_tranche(tranche_id="tranche-sn-03", amount_usd=10000000.0)
    assert receipt["tranche_id"] == "tranche-sn-03"
    assert receipt["status"] == "SETTLED_FUNDS_CLEARED"
    assert receipt["covenant_status"] == "VERIFIED_COMPLIANT"
    assert "clearing_agent" in receipt
    assert "settlement_wire_reference" in receipt
