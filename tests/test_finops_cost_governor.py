import pytest
from app.services.finance.finops_cost_governor import FinopsCostGovernorService


@pytest.fixture
def temp_finops_service(tmp_path):
    ledger = str(tmp_path / "test_finops_ledger.json")
    return FinopsCostGovernorService(ledger_path=ledger)


def test_finops_telemetry_initialization(temp_finops_service):
    telem = temp_finops_service.get_telemetry()
    assert telem["hourly_burn_usd"] > 0
    assert telem["gross_margin_pct"] >= 78.0
    assert telem["cost_per_scan_usd"] < telem["target_cost_per_scan_usd"]
    assert telem["budget_status"] == "HEALTHY_MARGIN_COMPLIANT"


def test_finops_workloads_listing(temp_finops_service):
    workloads = temp_finops_service.get_workloads()
    assert len(workloads) >= 4
    h100 = next(w for w in workloads if "H100" in w["id"])
    assert h100["utilization_pct"] > 90.0


def test_finops_optimize_workload(temp_finops_service):
    receipt = temp_finops_service.optimize_workload(
        workload_id="WKL-AZURE-VECTOR-STORE",
        action="RIGHTSIZE_AND_THROTTLE",
        throttle_budget_pct=20.0,
    )
    assert receipt["governor_status"] == "UNIT_ECONOMICS_RIGHTSIZED"
    assert "SEAL-FINOPS-" in receipt["finops_verification_seal"]
    assert receipt["cost_reduction_achieved_usd"] > 0
    assert receipt["projected_annual_savings_usd"] > 0

    # Ensure telemetry reflects improvement
    telem = temp_finops_service.get_telemetry()
    assert telem["gross_margin_pct"] > 81.4
