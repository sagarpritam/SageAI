import pytest
from app.services.security.wheeler_eraser_sentinel import wheeler_eraser_sentinel

def test_wheeler_eraser_posture():
    posture = wheeler_eraser_sentinel.get_posture()
    assert posture["sentinel_id"] == "WHEELER-ERASER-SENTINEL-01"
    assert posture["eraser_architecture"] == "ENTANGLED_IDLER_RETROCAUSAL_BEAM_SPLITTER"
    assert posture["sidechannel_leakage_rejection_db"] <= -145.0
    assert posture["active_eraser_sectors"] >= 4

def test_wheeler_eraser_erase_which_way():
    receipt = wheeler_eraser_sentinel.erase_which_way(
        sector_id="WHEELER-DELAYED-CHOICE-CORE",
        optical_delay_ns=0.5
    )
    assert receipt["erasure_id"].startswith("WHEELER-ERASE-")
    assert receipt["sector_id"] == "WHEELER-DELAYED-CHOICE-CORE"
    assert receipt["optical_delay_ns"] == 0.5
    assert receipt["status"] == "WHICH_WAY_INFORMATION_ERASED"
