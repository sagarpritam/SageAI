import pytest
from app.services.security.supergravity_green_schwarz_sentinel import supergravity_sentinel_service

def test_supergravity_green_schwarz_posture_and_manifolds():
    posture = supergravity_sentinel_service.get_posture()
    assert posture["sentinel_id"] == "SGGS-GREEN-SCHWARZ-01"
    assert posture["supergravity_dimension"] == 10
    assert posture["sidechannel_leakage_rejection_db"] <= -110.0
    assert posture["active_anomaly_manifolds"] >= 4

    manifolds = supergravity_sentinel_service.get_manifolds()
    assert len(manifolds) >= 4
    m_ids = [m["manifold_id"] for m in manifolds]
    assert "E8-XE8-HETEROTIC-STRING" in m_ids

def test_cancel_anomaly_polynomial():
    receipt = supergravity_sentinel_service.cancel_anomaly_polynomial(
        manifold_id="E8-XE8-HETEROTIC-STRING",
        differential_form_order=12
    )
    assert receipt["cancellation_id"].startswith("SGGS-CANCEL-")
    assert receipt["manifold_id"] == "E8-XE8-HETEROTIC-STRING"
    assert receipt["differential_form_order"] == 12
    assert receipt["residual_anomaly"] == 0.0
    assert receipt["status"] == "ANOMALY_POLYNOMIAL_CANCELLED"
