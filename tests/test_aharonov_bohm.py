import pytest
from app.services.security.aharonov_bohm_sentinel import aharonov_bohm_sentinel

def test_aharonov_bohm_posture():
    posture = aharonov_bohm_sentinel.get_posture()
    assert posture["sentinel_id"] == "AHARONOV-BOHM-SENTINEL-01"
    assert posture["gauge_phase_formulation"] == "NON_LOCAL_WILSON_LOOP_VECTOR_POTENTIAL"
    assert posture["sidechannel_leakage_rejection_db"] <= -142.0
    assert posture["active_phase_sectors"] >= 4

def test_aharonov_bohm_audit_gauge_phase():
    receipt = aharonov_bohm_sentinel.audit_gauge_phase(
        sector_id="AHARONOV-BOHM-SOLENOID-CORE",
        enclosed_flux_webers=2.07e-15
    )
    assert receipt["audit_id"].startswith("AB-AUDIT-")
    assert receipt["sector_id"] == "AHARONOV-BOHM-SOLENOID-CORE"
    assert receipt["phase_shift_radians"] == 3.14159
    assert receipt["status"] == "GAUGE_PHASE_AUDITED_AND_SEALED"
