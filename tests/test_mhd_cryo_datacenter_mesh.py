import os
import pytest
from app.services.infrastructure.mhd_cryo_datacenter_mesh import MhdCryoDatacenterMeshService

@pytest.fixture
def service(tmp_path):
    ledger = tmp_path / "mhd_cryo_datacenter_ledger.json"
    root_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    src_ledger = os.path.join(root_dir, "artifacts", "infrastructure", "mhd_cryo_datacenter_ledger.json")
    with open(src_ledger, "r", encoding="utf-8") as f:
        content = f.read()
    with open(ledger, "w", encoding="utf-8") as f:
        f.write(content)
    return MhdCryoDatacenterMeshService(ledger_path=str(ledger))

def test_get_reactor_telemetry(service):
    telemetry = service.get_reactor_telemetry()
    assert telemetry["status"] == "ABYSSAL_MHD_CRYO_EQUILIBRIUM"
    assert telemetry["ocean_depth_m"] >= 3000.0
    assert telemetry["ambient_seawater_temp_c"] < 5.0
    assert telemetry["cooling_pue"] < 1.05
    assert telemetry["moving_mechanical_parts"] == 0

def test_get_pods(service):
    pods = service.get_pods()
    assert len(pods) >= 4
    first = pods[0]
    assert "pod_id" in first
    assert first["compute_capacity_mw"] > 0
    assert first["status"] == "SUPERCONDUCTING_LOCKED"

def test_modulate_mhd_pump(service):
    res = service.modulate_mhd_pump(
        pod_id="pod-mhd-abyssal-01",
        target_magnetic_field_tesla=8.8
    )
    assert res["success"] is True
    assert res["status"] == "MHD_CONVECTION_OPTIMIZED"
    assert res["target_magnetic_field_tesla"] == 8.8
    assert res["seawater_volumetric_flow_m3_s"] > 0
    assert "receipt_id" in res
