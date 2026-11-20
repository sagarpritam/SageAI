import pytest
from app.services.security.fqhe_anyonic_sentinel import fqhe_anyonic_sentinel

def test_fqhe_anyonic_posture():
    posture = fqhe_anyonic_sentinel.get_posture()
    assert posture["sentinel_id"] == "FQHE-ANYONIC-SENTINEL-01"
    assert posture["filling_factor_series"] == "LAUGHLIN_JAIN_COMPOSITE_FERMION_NU_1_3_AND_5_2"
    assert posture["sidechannel_leakage_rejection_db"] <= -148.0
    assert posture["active_braid_sectors"] >= 4

def test_fqhe_anyonic_audit_braid():
    receipt = fqhe_anyonic_sentinel.audit_anyonic_braid(
        sector_id="LAUGHLIN-QUASIPARTICLE-CORE",
        braid_operations=16
    )
    assert receipt["audit_id"].startswith("FQHE-AUDIT-")
    assert receipt["sector_id"] == "LAUGHLIN-QUASIPARTICLE-CORE"
    assert receipt["filling_factor_nu"] == "1/3"
    assert receipt["status"] == "ANYONIC_BRAID_AUDITED_AND_SEALED"
