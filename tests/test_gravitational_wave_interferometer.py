import pytest
from app.services.infrastructure.gravitational_wave_interferometer import gravitational_wave_service

def test_gravitational_wave_interferometer_telemetry_and_arms():
    telemetry = gravitational_wave_service.get_telemetry()
    assert telemetry["interferometer_id"] == "GWIS-LISA-DECIGO-DEEPSPACE-01"
    assert telemetry["arm_length_km"] >= 2500000.0
    assert telemetry["strain_sensitivity_h_per_sqrt_hz"] <= 1.0e-20
    assert telemetry["inter_satellite_optical_throughput_pbps"] >= 1000.0
    assert telemetry["active_constellation_arms"] >= 4

    arms = gravitational_wave_service.get_arms()
    assert len(arms) >= 4
    arm_ids = [a["arm_id"] for a in arms]
    assert "GWIS-ARM-LISA-ALPHA" in arm_ids

def test_tune_gravitational_wave_phase():
    receipt = gravitational_wave_service.tune_phase(
        arm_id="GWIS-ARM-LISA-ALPHA",
        phase_trim_rad=0.00002
    )
    assert receipt["tuning_id"].startswith("GWIS-TUNE-")
    assert receipt["arm_id"] == "GWIS-ARM-LISA-ALPHA"
    assert receipt["carrier_phase_offset_rad"] <= 0.00012
    assert receipt["status"] == "PHASE_LOCK_SYNCHRONIZED"
