import pytest
from app.services.infrastructure.quantum_hall_skyrmion_backbone import quantum_hall_skyrmion_service

def test_quantum_hall_skyrmion_telemetry_and_textures():
    telemetry = quantum_hall_skyrmion_service.get_telemetry()
    assert telemetry["backbone_id"] == "QHSB-TOPOLOGICAL-SKYRMION-01"
    assert telemetry["landau_filling_factor_nu"] == 1.0
    assert telemetry["skyrmion_spin_flip_count_ns"] >= 3.0
    assert telemetry["network_throughput_petabits_per_sec"] >= 1500.0
    assert telemetry["active_spin_textures"] >= 4

    textures = quantum_hall_skyrmion_service.get_textures()
    assert len(textures) >= 4
    ids = [t["texture_id"] for t in textures]
    assert "QHSB-TEXTURE-LATTICE-TRIANGULAR" in ids

def test_pump_quantum_hall_skyrmion_precession():
    receipt = quantum_hall_skyrmion_service.pump_precession(
        texture_id="QHSB-TEXTURE-LATTICE-TRIANGULAR",
        pump_frequency_ghz=14.5
    )
    assert receipt["pumping_id"].startswith("QHSB-PUMP-")
    assert receipt["texture_id"] == "QHSB-TEXTURE-LATTICE-TRIANGULAR"
    assert receipt["achieved_q_factor"] > 850000
    assert receipt["status"] == "SPIN_PRECESSION_PUMPED"
