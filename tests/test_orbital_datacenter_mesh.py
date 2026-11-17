import pytest
from app.services.infrastructure.orbital_datacenter_mesh import OrbitalDatacenterMeshService

def test_orbital_datacenter_telemetry():
    service = OrbitalDatacenterMeshService()
    telemetry = service.get_mesh_telemetry()
    assert telemetry["constellation_id"] == "orbital-dc-sspo-constellation-01"
    assert telemetry["status"] == "ORBITAL_STATION_NOMINAL"
    assert telemetry["total_satellite_nodes"] >= 8
    assert telemetry["orbital_compute_capacity_pflops"] > 50.0
    assert telemetry["carbon_footprint_g_co2_per_kwh"] == 0.0

def test_orbital_datacenter_nodes():
    service = OrbitalDatacenterMeshService()
    nodes = service.get_nodes()
    assert len(nodes) >= 4
    n_ids = [n["node_id"] for n in nodes]
    assert "sat-compute-sspo-01" in n_ids
    assert any("NOMINAL" in n["status"] for n in nodes)

def test_orbital_datacenter_dispatch():
    service = OrbitalDatacenterMeshService()
    res = service.dispatch_inference_job(
        node_id="sat-compute-sspo-01",
        workload="Real-Time Earth Observation LLM"
    )
    assert res["success"] is True
    assert res["job_id"].startswith("ORB-DISPATCH-")
    assert res["latency_downlink_ms"] < 50.0
    assert res["status"] == "ORBITAL_INFERENCE_JOB_COMPLETED"
