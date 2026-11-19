import pytest
from app.services.security.noncommutative_geometry_sentinel import noncommutative_geometry_service

def test_noncommutative_geometry_posture_and_manifolds():
    posture = noncommutative_geometry_service.get_posture()
    assert posture["sentinel_id"] == "NCGS-CONNES-SPECTRAL-01"
    assert posture["ko_dimension"] == 8
    assert posture["sidechannel_leakage_rejection_db"] <= -100.0
    assert posture["active_spectral_manifolds"] >= 4

    manifolds = noncommutative_geometry_service.get_manifolds()
    assert len(manifolds) >= 4
    m_ids = [m["manifold_id"] for m in manifolds]
    assert "NCGS-MANIFOLD-CONNES-SM" in m_ids

def test_evaluate_spectral_action():
    receipt = noncommutative_geometry_service.evaluate_spectral_action(
        manifold_id="NCGS-MANIFOLD-CONNES-SM",
        cutoff_scale_gev=1.0e16
    )
    assert receipt["spectral_eval_id"].startswith("NCGS-EVAL-")
    assert receipt["manifold_id"] == "NCGS-MANIFOLD-CONNES-SM"
    assert receipt["status"] == "SPECTRAL_ACTION_SEALED"
