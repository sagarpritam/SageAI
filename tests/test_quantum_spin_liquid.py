import pytest
from app.services.infrastructure.quantum_spin_liquid_backbone import quantum_spin_liquid_service

def test_quantum_spin_liquid_telemetry_and_ribbons():
    telemetry = quantum_spin_liquid_service.get_telemetry()
    assert telemetry["backbone_id"] == "QSLB-KITAEV-MAJORANA-01"
    assert telemetry["thermal_hall_conductance_half_integer"] == 0.5
    assert telemetry["network_throughput_petabits_per_sec"] >= 1800.0
    assert telemetry["active_ribbon_channels"] >= 4

    ribbons = quantum_spin_liquid_service.get_ribbons()
    assert len(ribbons) >= 4
    r_ids = [r["ribbon_id"] for r in ribbons]
    assert "QSLB-RIBBON-KITAEV-ALPHA" in r_ids

def test_tune_quantum_spin_liquid_vortex():
    receipt = quantum_spin_liquid_service.tune_vortex(
        ribbon_id="QSLB-RIBBON-KITAEV-ALPHA",
        flux_quantum_bias=0.5
    )
    assert receipt["tuning_id"].startswith("QSLB-TUNE-")
    assert receipt["ribbon_id"] == "QSLB-RIBBON-KITAEV-ALPHA"
    assert receipt["flux_vortices_stabilized"] >= 20
    assert receipt["status"] == "VISON_VORTEX_TUNED_LOCKED"
