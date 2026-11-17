import pytest
from app.services.infrastructure.fso_urban_mesh import FsoUrbanMeshService

def test_fso_mesh_telemetry():
    service = FsoUrbanMeshService()
    telemetry = service.get_mesh_telemetry()
    assert telemetry["mesh_id"] == "fso-metro-terabit-mesh-01"
    assert telemetry["status"] == "TURBULENCE_COMPENSATED_ACTIVE"
    assert telemetry["aggregate_bandwidth_tbps"] >= 10.0
    assert telemetry["adaptive_optics_correction_hz"] >= 5000
    assert telemetry["atmospheric_availability_pct"] >= 99.99

def test_fso_mesh_links():
    service = FsoUrbanMeshService()
    links = service.get_links()
    assert len(links) >= 4
    l_ids = [l["link_id"] for l in links]
    assert "fso-link-nyse-nj" in l_ids
    assert "fso-link-ldn-slough" in l_ids
    assert all("OPERATIONAL" in l["status"] for l in links)

def test_fso_calibrate_optics():
    service = FsoUrbanMeshService()
    receipt = service.calibrate_optics(link_id="fso-link-nyse-nj")
    assert receipt["success"] is True
    assert receipt["receipt_id"].startswith("FSO-CALIB-")
    assert receipt["calibrated_snr_db"] > 30.0
    assert receipt["status"] == "ADAPTIVE_OPTICS_LOCKED"
