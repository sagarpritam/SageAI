import os
import pytest
from app.services.finance.sovereign_cds_clearing import SovereignCdsClearingService

@pytest.fixture
def service(tmp_path):
    ledger = tmp_path / "sovereign_cds_clearing_ledger.json"
    root_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    src_ledger = os.path.join(root_dir, "artifacts", "finance", "sovereign_cds_clearing_ledger.json")
    with open(src_ledger, "r", encoding="utf-8") as f:
        content = f.read()
    with open(ledger, "w", encoding="utf-8") as f:
        f.write(content)
    return SovereignCdsClearingService(ledger_path=str(ledger))

def test_get_clearing_summary(service):
    summary = service.get_clearing_summary()
    assert summary["status"] == "BILATERAL_NETTING_ACTIVE"
    assert summary["total_gross_notional_usd"] >= 10000000000.0
    assert summary["multilateral_netting_efficiency_pct"] >= 90.0
    assert summary["clearinghouse_collateral_ratio_pct"] > 200.0

def test_get_swaps(service):
    swaps = service.get_swaps()
    assert len(swaps) >= 4
    first = swaps[0]
    assert "swap_id" in first
    assert first["gross_notional_usd"] > 0
    assert first["clearing_status"] == "FULLY_COLLATERALIZED"

def test_rebalance_cds_margin(service):
    res = service.rebalance_cds_margin(
        swap_id="cds-g10-sovereign-basket",
        variation_margin_usd=15000000.0
    )
    assert res["success"] is True
    assert res["status"] == "COLLATERAL_MARGIN_OPTIMIZED"
    assert res["variation_margin_applied_usd"] == 15000000.0
    assert "receipt_id" in res
