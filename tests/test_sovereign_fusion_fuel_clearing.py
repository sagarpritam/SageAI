import pytest
from app.services.finance.sovereign_fusion_fuel_clearing import SovereignFusionFuelClearingService


@pytest.fixture
def fusion_service(tmp_path):
    test_ledger = tmp_path / "test_fusion_fuel_ledger.json"
    return SovereignFusionFuelClearingService(ledger_path=str(test_ledger))


def test_fusion_summary_initialization(fusion_service):
    summary = fusion_service.get_summary()
    assert summary["clearinghouse_id"] == "fusion-fuel-clearinghouse-01"
    assert summary["status"] == "BASEL_III_FUSION_RESERVE_ACTIVE"
    assert summary["total_custodial_deuterium_kg"] >= 10000.0
    assert summary["total_custodial_helium3_kg"] >= 5000.0
    assert summary["clearinghouse_valuation_usd"] >= 5000000000.0


def test_fusion_vaults_listing(fusion_service):
    vaults = fusion_service.list_vaults()
    assert isinstance(vaults, list)


def test_settle_fusion_forward(fusion_service):
    res = fusion_service.settle_forward(
        vault_id="fusion-vault-cadarache-01",
        settlement_usd=65000000.0,
        deuterium_kg=120.0,
        helium3_kg=45.0,
    )
    assert res["success"] is True
    assert res["status"] == "FUSION_FUEL_FORWARD_SETTLED"
    assert "FUS-CLR-" in res["receipt_id"]
    assert res["settlement_usd"] == 65000000.0
    assert res["deuterium_kg_allocated"] == 120.0
    assert res["helium3_kg_allocated"] == 45.0
