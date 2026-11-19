import pytest
from app.services.infrastructure.topological_crystalline_insulator_bus import tci_bus_service

def test_topological_crystalline_insulator_telemetry_and_channels():
    telemetry = tci_bus_service.get_telemetry()
    assert telemetry["bus_id"] == "TCI-SNTE-MIRROR-BUS-01"
    assert telemetry["mirror_chern_number_nm"] == -2
    assert telemetry["bus_throughput_petabits_per_sec"] >= 2000.0
    assert telemetry["active_crystal_channels"] >= 4

    channels = tci_bus_service.get_channels()
    assert len(channels) >= 4
    c_ids = [c["channel_id"] for c in channels]
    assert "SNTE-SURFACE-001" in c_ids

def test_modulate_mirror_symmetry():
    receipt = tci_bus_service.modulate_mirror_symmetry(
        channel_id="SNTE-SURFACE-001",
        strain_percent=0.05
    )
    assert receipt["modulation_id"].startswith("TCIB-MOD-")
    assert receipt["channel_id"] == "SNTE-SURFACE-001"
    assert receipt["piezoelectric_strain_percent"] == 0.05
    assert receipt["status"] == "MIRROR_SYMMETRY_MODULATED_LOCKED"
