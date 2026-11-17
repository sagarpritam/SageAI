"""
Unit tests for Low Earth Orbit (LEO) Satellite Interconnect & Direct-to-Cell Sovereign Uplink Mesh
"""

import pytest
from app.services.infrastructure.leo_satellite_uplink_mesh import leo_satellite_service


def test_leo_satellite_telemetry():
    telemetry = leo_satellite_service.get_telemetry()
    assert isinstance(telemetry, dict)
    assert telemetry.get("total_satellites_linked", 0) >= 64
    assert telemetry.get("active_constellations_count", 0) >= 3
    assert telemetry.get("inter_satellite_laser_links", 0) >= 120
    assert "ML-KEM-1024" in telemetry.get("mesh_encryption", "")


def test_leo_satellite_constellations():
    constellations = leo_satellite_service.get_constellations()
    assert isinstance(constellations, list)
    assert len(constellations) >= 3
    first = constellations[0]
    assert "constellation_id" in first
    assert "operator" in first
    assert "laser_crosslinks_active" in first
    assert first["signal_quality_pct"] > 95.0


def test_leo_satellite_switch_uplink():
    receipt = leo_satellite_service.switch_uplink(constellation_id="starlink-direct-gen2", reason="TERRESTRIAL_FIBER_CUT_SIMULATION")
    assert receipt["constellation_id"] == "starlink-direct-gen2"
    assert receipt["status"] == "ORBITAL_LINK_CONVERGED"
    assert receipt["packet_loss_pct"] == 0.0
    assert "switch_id" in receipt
    assert "encryption_seal" in receipt
