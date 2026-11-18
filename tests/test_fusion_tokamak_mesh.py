import os
import pytest
from app.services.infrastructure.fusion_tokamak_mesh import FusionTokamakMeshService

@pytest.fixture
def service(tmp_path):
    ledger = tmp_path / "fusion_tokamak_ledger.json"
    root_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    src_ledger = os.path.join(root_dir, "artifacts", "infrastructure", "fusion_tokamak_ledger.json")
    with open(src_ledger, "r", encoding="utf-8") as f:
        content = f.read()
    with open(ledger, "w", encoding="utf-8") as f:
        f.write(content)
    return FusionTokamakMeshService(ledger_path=str(ledger))

def test_get_reactor_telemetry(service):
    telemetry = service.get_reactor_telemetry()
    assert telemetry["status"] == "STEADY_STATE_BURNING_PLASMA_ACTIVE"
    assert telemetry["plasma_core_temp_million_c"] >= 100.0
    assert telemetry["net_electrical_output_mw"] >= 500.0
    assert telemetry["power_usage_effectiveness_pue"] < 1.05

def test_get_reactors(service):
    reactors = service.get_reactors()
    assert len(reactors) >= 4
    first = reactors[0]
    assert "reactor_id" in first
    assert first["fusion_q_gain"] >= 10.0
    assert first["status"] == "BURNING_PLASMA_LOCKED"

def test_modulate_tokamak_plasma(service):
    res = service.modulate_tokamak_plasma(
        reactor_id="reactor-torus-alpha-01",
        throttle_pct=105.0
    )
    assert res["success"] is True
    assert res["status"] == "TOROIDAL_PLASMA_MODULATION_APPLIED"
    assert res["plasma_throttle_pct"] == 105.0
    assert res["net_output_mw"] > 0
    assert "receipt_id" in res
