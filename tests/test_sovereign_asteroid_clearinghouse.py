import pytest
from app.services.finance.sovereign_asteroid_clearinghouse import SovereignAsteroidClearingService


@pytest.fixture
def asteroid_service(tmp_path):
    test_ledger = tmp_path / "test_asteroid_ledger.json"
    return SovereignAsteroidClearingService(ledger_path=str(test_ledger))


def test_asteroid_summary_initialization(asteroid_service):
    summary = asteroid_service.get_summary()
    assert summary["clearinghouse_id"] == "asteroid-platinum-nickel-clearing-01"
    assert summary["status"] == "ORBITAL_METALLIC_OFFTAKE_ACTIVE"
    assert summary["assayed_platinum_group_tons"] >= 2000.0
    assert summary["clearinghouse_valuation_usd"] >= 5000000000.0


def test_asteroid_listing(asteroid_service):
    asteroids = asteroid_service.list_asteroids()
    assert isinstance(asteroids, list)


def test_settle_voucher(asteroid_service):
    res = asteroid_service.settle_voucher(
        asteroid_id="nea-1986-da-01",
        settlement_usd=85000000.0,
        platinum_tons=35.0,
        nickel_tons=42000.0,
    )
    assert res["success"] is True
    assert res["status"] == "ASTEROID_OFFTAKE_VOUCHER_SETTLED"
    assert "AST-VCHR-" in res["receipt_id"]
    assert res["settlement_usd"] == 85000000.0
    assert res["platinum_tons_allocated"] == 35.0
    assert res["nickel_tons_allocated"] == 42000.0
