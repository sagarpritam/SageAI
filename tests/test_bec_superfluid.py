import pytest
from app.services.infrastructure.bec_superfluid_bus import bec_superfluid_bus

def test_bec_superfluid_telemetry():
    telemetry = bec_superfluid_bus.get_telemetry()
    assert telemetry["bus_id"] == "BEC-SUPERFLUID-BUS-01"
    assert telemetry["condensate_equation"] == "GROSS_PITAEVSKII_PSI_SQRT_N0_EXP_I_THETA"
    assert telemetry["optical_bus_throughput_pbps"] >= 4600.0
    assert telemetry["active_superfluid_channels"] >= 4

def test_bec_superfluid_modulate_flow():
    receipt = bec_superfluid_bus.modulate_flow(
        channel_id="BEC-CONDENSATE-ALPHA",
        target_velocity_mm_s=3.25
    )
    assert receipt["modulation_id"].startswith("BEC-MOD-")
    assert receipt["channel_id"] == "BEC-CONDENSATE-ALPHA"
    assert receipt["superfluid_velocity_mm_s"] == 3.25
    assert receipt["status"] == "SUPERFLUID_FLOW_MODULATED"
