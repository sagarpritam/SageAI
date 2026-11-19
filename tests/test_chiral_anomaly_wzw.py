import pytest
from app.services.security.chiral_anomaly_wzw_sentinel import chiral_anomaly_wzw_service

def test_chiral_anomaly_wzw_posture_and_manifolds():
    posture = chiral_anomaly_wzw_service.get_posture()
    assert posture["sentinel_id"] == "CAWS-WESS-ZUMINO-WITTEN-01"
    assert posture["five_form_differential_degree"] == 5
    assert posture["sidechannel_leakage_rejection_db"] <= -100.0
    assert posture["active_anomaly_manifolds"] >= 4

    manifolds = chiral_anomaly_wzw_service.get_manifolds()
    assert len(manifolds) >= 4
    m_ids = [m["manifold_id"] for m in manifolds]
    assert "CAWS-MANIFOLD-SU3-CHIRAL" in m_ids

def test_evaluate_wzw_cocycle():
    receipt = chiral_anomaly_wzw_service.evaluate_cocycle(
        manifold_id="CAWS-MANIFOLD-SU3-CHIRAL",
        differential_order=5
    )
    assert receipt["evaluation_id"].startswith("CAWS-EVAL-")
    assert receipt["manifold_id"] == "CAWS-MANIFOLD-SU3-CHIRAL"
    assert receipt["differential_order"] == 5
    assert receipt["status"] == "WZW_COCYCLE_EVALUATED_SEALED"
