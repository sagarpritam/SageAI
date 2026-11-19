import pytest
from app.services.security.scft_bootstrap_sentinel import scft_bootstrap_service

def test_scft_bootstrap_posture_and_sectors():
    posture = scft_bootstrap_service.get_posture()
    assert posture["sentinel_id"] == "SCFT-BOOTSTRAP-01"
    assert posture["spacetime_dimension"] == 4
    assert posture["sidechannel_leakage_rejection_db"] <= -115.0
    assert posture["active_bootstrap_sectors"] >= 4

    sectors = scft_bootstrap_service.get_sectors()
    assert len(sectors) >= 4
    s_ids = [s["sector_id"] for s in sectors]
    assert "MINIMAL-ARGYRES-DOUGLAS" in s_ids

def test_solve_crossing_bounds():
    receipt = scft_bootstrap_service.solve_crossing_bounds(
        sector_id="MINIMAL-ARGYRES-DOUGLAS",
        derivative_order=24
    )
    assert receipt["solve_id"].startswith("SCFT-SOLVE-")
    assert receipt["sector_id"] == "MINIMAL-ARGYRES-DOUGLAS"
    assert receipt["polynomial_vector_derivative_order"] == 24
    assert receipt["status"] == "CROSSING_BOUNDS_EXTREMAL_VERIFIED"
