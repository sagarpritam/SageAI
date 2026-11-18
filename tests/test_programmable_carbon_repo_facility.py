import pytest
from app.services.finance.programmable_carbon_repo_facility import ProgrammableCarbonRepoService


@pytest.fixture
def repo_service():
    return ProgrammableCarbonRepoService()


def test_get_summary(repo_service):
    summary = repo_service.get_summary()
    assert summary["facility_id"] == "carbon-repo-liquidity-engine-01"
    assert summary["status"] == "SOVEREIGN_CARBON_REPO_ACTIVE"
    assert summary["total_eligible_carbon_collateral_usd"] > 1e10
    assert summary["active_overnight_repo_volume_usd"] > 1e9
    assert summary["overnight_repo_rate_pct"] > 0.0
    assert summary["haircut_pct"] <= 5.0


def test_list_facilities(repo_service):
    facilities = repo_service.list_facilities()
    assert isinstance(facilities, list)
    assert len(facilities) >= 4
    facility_ids = [f["facility_id"] for f in facilities]
    assert "repo-gsib-overnight-a" in facility_ids
    assert "repo-central-bank-window-b" in facility_ids


def test_execute_repo(repo_service):
    res = repo_service.execute_repo("repo-gsib-overnight-a", repo_amount_usd=75000000.0)
    assert res["success"] is True
    assert res["receipt_id"].startswith("REPO-TX-")
    assert res["facility_id"] == "repo-gsib-overnight-a"
    assert res["repo_notional_usd"] == 75000000.0
    assert res["status"] == "CARBON_REPO_LIQUIDITY_DISBURSED"
