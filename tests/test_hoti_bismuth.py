import pytest
from app.services.infrastructure.hoti_bismuth_backbone import hoti_bismuth_service

def test_hoti_bismuth_telemetry_and_channels():
    telemetry = hoti_bismuth_service.get_telemetry()
    assert telemetry["backbone_id"] == "HOTI-BISMUTH-HINGE-01"
    assert telemetry["fractional_corner_charge_e"] == 0.5
    assert telemetry["network_throughput_petabits_per_sec"] >= 2000.0
    assert telemetry["active_hoti_channels"] >= 4

    channels = hoti_bismuth_service.get_channels()
    assert len(channels) >= 4
    c_ids = [c["channel_id"] for c in channels]
    assert "BISMUTH-HINGE-01" in c_ids

def test_tune_corner_mode():
    receipt = hoti_bismuth_service.tune_corner_mode(
        channel_id="BISMUTH-HINGE-01",
        bias_potential_mv=15.0
    )
    assert receipt["tuning_id"].startswith("HOTI-TUNE-")
    assert receipt["channel_id"] == "BISMUTH-HINGE-01"
    assert receipt["hinge_bias_potential_mv"] == 15.0
    assert receipt["status"] == "CORNER_MODE_TUNED_LOCKED"
