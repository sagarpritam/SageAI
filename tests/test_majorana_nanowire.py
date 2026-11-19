import pytest
from app.services.infrastructure.majorana_nanowire_backbone import majorana_nanowire_service

def test_majorana_nanowire_telemetry_and_channels():
    telemetry = majorana_nanowire_service.get_telemetry()
    assert telemetry["backbone_id"] == "MZM-NANOWIRE-SHUTTLE-01"
    assert telemetry["rashba_spin_orbit_ev_angstrom"] == 0.2
    assert telemetry["bus_throughput_petabits_per_sec"] >= 2500.0
    assert telemetry["active_nanowire_channels"] >= 4

    channels = majorana_nanowire_service.get_channels()
    assert len(channels) >= 4
    c_ids = [c["channel_id"] for c in channels]
    assert "INAS-AL-NANOWIRE-ALPHA" in c_ids

def test_shuttle_braid():
    receipt = majorana_nanowire_service.shuttle_braid(
        channel_id="INAS-AL-NANOWIRE-ALPHA",
        gate_bias_mv=45.0
    )
    assert receipt["shuttle_id"].startswith("MZM-SHUTTLE-")
    assert receipt["channel_id"] == "INAS-AL-NANOWIRE-ALPHA"
    assert receipt["gate_voltage_bias_mv"] == 45.0
    assert receipt["status"] == "MZM_BRAID_CYCLE_COMPLETED"
