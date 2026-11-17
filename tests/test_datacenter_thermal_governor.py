import pytest
from app.services.infrastructure.datacenter_thermal_governor import DatacenterThermalGovernorService

def test_datacenter_thermal_telemetry():
    service = DatacenterThermalGovernorService()
    telemetry = service.get_thermal_telemetry()
    assert telemetry["fleet_id"] == "dc-hyperscale-thermal-mesh"
    assert telemetry["status"] == "OPTIMAL"
    assert telemetry["aggregate_pue"] < 1.05
    assert telemetry["total_cooling_capacity_mw"] > 100.0
    assert telemetry["renewable_mix_percentage"] > 90.0

def test_datacenter_immersion_pods():
    service = DatacenterThermalGovernorService()
    pods = service.get_immersion_pods()
    assert len(pods) >= 4
    pod_ids = [p["pod_id"] for p in pods]
    assert "pod-01-atlantis-subsea" in pod_ids
    assert "pod-02-nordic-immersion" in pod_ids

def test_datacenter_optimize_cooling():
    service = DatacenterThermalGovernorService()
    res = service.optimize_cooling_loop(
        pod_id="pod-04-alpine-hydro",
        flow_boost_pct=20
    )
    assert res["success"] is True
    assert res["target_pod"] == "pod-04-alpine-hydro"
    assert res["optimized_pue"] <= res["previous_pue"]
    assert res["status"] == "COOLING_LOOP_OPTIMIZED"
