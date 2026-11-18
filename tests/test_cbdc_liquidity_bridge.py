import os
import pytest
from app.services.finance.cbdc_liquidity_bridge import CbdcLiquidityBridgeService

@pytest.fixture
def service(tmp_path):
    ledger = tmp_path / "cbdc_liquidity_ledger.json"
    root_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    src_ledger = os.path.join(root_dir, "artifacts", "finance", "cbdc_liquidity_ledger.json")
    with open(src_ledger, "r", encoding="utf-8") as f:
        content = f.read()
    with open(ledger, "w", encoding="utf-8") as f:
        f.write(content)
    return CbdcLiquidityBridgeService(ledger_path=str(ledger))

def test_get_bridge_summary(service):
    summary = service.get_bridge_summary()
    assert summary["status"] == "ATOMIC_RTGS_SETTLEMENT_ACTIVE"
    assert summary["daily_settlement_volume_usd"] >= 10000000000.0
    assert summary["connected_central_banks"] >= 8
    assert summary["counterparty_slippage_bps"] == 0.0

def test_get_corridors(service):
    corridors = service.get_corridors()
    assert len(corridors) >= 4
    first = corridors[0]
    assert "corridor_id" in first
    assert first["daily_volume_usd"] > 0
    assert first["pvp_status"] == "ATOMIC_FINALITY_LOCKED"

def test_settle_atomic_transfer(service):
    res = service.settle_atomic_transfer(
        corridor_id="corridor-usd-fednow-eur",
        transfer_amount_usd=50000000.0
    )
    assert res["success"] is True
    assert res["status"] == "ATOMIC_PVP_SETTLED_FINAL"
    assert res["settled_amount_usd"] == 50000000.0
    assert "receipt_id" in res
