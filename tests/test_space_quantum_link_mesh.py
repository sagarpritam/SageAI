import pytest
from app.services.infrastructure.space_quantum_link_mesh import SpaceQuantumLinkMeshService

def test_space_quantum_link_telemetry():
    service = SpaceQuantumLinkMeshService()
    telemetry = service.get_mesh_telemetry()
    assert telemetry["mesh_id"] == "space-fso-qkd-interconnect"
    assert telemetry["status"] == "CONVERGED_LOCKED"
    assert telemetry["optical_bandwidth_gbps"] > 1.0
    assert telemetry["mean_quantum_ber_pct"] < 1.0
    assert telemetry["active_optical_transceivers"] >= 4

def test_space_quantum_ground_stations():
    service = SpaceQuantumLinkMeshService()
    stations = service.get_ground_stations()
    assert len(stations) >= 4
    s_ids = [s["station_id"] for s in stations]
    assert "gs-haleakala-01" in s_ids
    assert "gs-atacama-03" in s_ids
    assert any(s["optical_channel_status"] == "LOCKED" for s in stations)

def test_space_quantum_align_laser():
    service = SpaceQuantumLinkMeshService()
    res = service.align_optical_laser(
        station_id="gs-atacama-03",
        target_satellite="Sage-LEO-Quantum-01"
    )
    assert res["success"] is True
    assert res["station_id"] == "gs-atacama-03"
    assert res["qber_pct"] < 0.5
    assert res["status"] == "OPTICAL_BEAM_CONVERGED_AND_LOCKED"
