import os
import pytest
from app.services.security.subsea_sonar_grid import SubseaSonarGridService

@pytest.fixture
def service(tmp_path):
    ledger = tmp_path / "subsea_sonar_ledger.json"
    root_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    src_ledger = os.path.join(root_dir, "artifacts", "security", "subsea_sonar_ledger.json")
    with open(src_ledger, "r", encoding="utf-8") as f:
        content = f.read()
    with open(ledger, "w", encoding="utf-8") as f:
        f.write(content)
    return SubseaSonarGridService(ledger_path=str(ledger))

def test_get_sonar_posture(service):
    posture = service.get_sonar_posture()
    assert posture["status"] == "DEEP_OCEAN_ACOUSTIC_SENTINEL_ACTIVE"
    assert posture["monitored_subsea_cables_km"] >= 40000.0
    assert posture["acoustic_hydrophone_nodes"] >= 1000
    assert posture["threat_detection_probability_pct"] >= 99.0

def test_get_cables(service):
    cables = service.get_cables()
    assert len(cables) >= 4
    first = cables[0]
    assert "cable_id" in first
    assert first["length_km"] > 0
    assert first["status"] == "ACOUSTIC_SHIELD_LOCKED"

def test_neutralize_subsea_threat(service):
    res = service.neutralize_subsea_threat(
        cable_id="cable-tat-14-north",
        acoustic_signature="AUTONOMOUS_UUV_TAMPER_ALERT"
    )
    assert res["success"] is True
    assert res["status"] == "SUBSEA_THREAT_NEUTRALIZED_SECURE"
    assert res["cable_id"] == "cable-tat-14-north"
    assert "receipt_id" in res
