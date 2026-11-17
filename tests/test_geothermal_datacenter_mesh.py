import pytest
from app.services.infrastructure.geothermal_datacenter_mesh import GeothermalDatacenterMeshService

def test_geothermal_reactor_telemetry():
    service = GeothermalDatacenterMeshService()
    telemetry = service.get_reactor_telemetry()
    assert telemetry["reactor_id"] == "geotherm-hypercore-iceland-01"
    assert telemetry["status"] == "SUPERCRITICAL_PHASE_ACTIVE"
    assert telemetry["borehole_steam_temp_c"] >= 400.0
    assert telemetry["total_electrical_generation_mw"] >= 200.0
    assert telemetry["power_usage_effectiveness_pue"] < 1.05
    assert telemetry["carbon_footprint_g_co2_per_kwh"] == 0.0

def test_geothermal_boreholes():
    service = GeothermalDatacenterMeshService()
    boreholes = service.get_boreholes()
    assert len(boreholes) >= 4
    b_ids = [b["borehole_id"] for b in boreholes]
    assert "borehole-iceland-bh01" in b_ids
    assert "borehole-iceland-bh02" in b_ids
    assert all("SUPERCRITICAL" in b["status"] for b in boreholes)

def test_modulate_reactor():
    service = GeothermalDatacenterMeshService()
    receipt = service.modulate_reactor(borehole_id="borehole-iceland-bh01", throttle_pct=95.0)
    assert receipt["success"] is True
    assert receipt["receipt_id"].startswith("GEO-MOD-")
    assert receipt["turbine_throttle_pct"] == 95.0
    assert receipt["generator_output_mw"] > 0
    assert receipt["status"] == "SUPERCRITICAL_MODULATION_APPLIED"
