import pytest
from app.services.infrastructure.berry_holonomic_bus import berry_holonomic_bus

def test_berry_holonomic_telemetry():
    telemetry = berry_holonomic_bus.get_telemetry()
    assert telemetry["bus_id"] == "BERRY-HOLONOMIC-BUS-01"
    assert telemetry["holonomic_connection"] == "NON_ABELIAN_WILCZEK_ZEE_GAUGE_POTENTIAL"
    assert telemetry["optical_bus_throughput_pbps"] >= 4400.0
    assert telemetry["active_holonomic_channels"] >= 4

def test_berry_holonomic_synthesize_gate():
    receipt = berry_holonomic_bus.synthesize_gate(
        channel_id="BERRY-PHASE-ALPHA",
        solid_angle_sr=1.25
    )
    assert receipt["synthesis_id"].startswith("BERRY-SYNTH-")
    assert receipt["channel_id"] == "BERRY-PHASE-ALPHA"
    assert receipt["solid_angle_sr"] == 1.25
    assert receipt["status"] == "HOLONOMIC_GATE_SYNTHESIZED"
