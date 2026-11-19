import pytest
from app.services.security.supersymmetric_localization_sentinel import susy_localization_service

def test_supersymmetric_localization_posture_and_sectors():
    posture = susy_localization_service.get_posture()
    assert posture["sentinel_id"] == "SUSY-LOC-SENTINEL-01"
    assert posture["spacetime_manifold"] == "FOUR_SPHERE_S4"
    assert posture["sidechannel_leakage_rejection_db"] <= -120.0
    assert posture["active_localization_sectors"] >= 4

    sectors = susy_localization_service.get_sectors()
    assert len(sectors) >= 4
    s_ids = [s["sector_id"] for s in sectors]
    assert "PESTUN-S4-LOCALIZATION" in s_ids

def test_evaluate_partition_function():
    receipt = susy_localization_service.evaluate_partition_function(
        sector_id="PESTUN-S4-LOCALIZATION",
        gauge_coupling_g=0.5
    )
    assert receipt["eval_id"].startswith("SUSY-LOC-EVAL-")
    assert receipt["sector_id"] == "PESTUN-S4-LOCALIZATION"
    assert receipt["gauge_coupling_g"] == 0.5
    assert receipt["status"] == "EXACT_PARTITION_EVALUATED_LOCKED"
