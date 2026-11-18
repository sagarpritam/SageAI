import os
import pytest
from app.services.security.haps_surveillance_dome import HapsSurveillanceDomeService

@pytest.fixture
def service(tmp_path):
    ledger = tmp_path / "haps_surveillance_ledger.json"
    root_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    src_ledger = os.path.join(root_dir, "artifacts", "security", "haps_surveillance_ledger.json")
    with open(src_ledger, "r", encoding="utf-8") as f:
        content = f.read()
    with open(ledger, "w", encoding="utf-8") as f:
        f.write(content)
    return HapsSurveillanceDomeService(ledger_path=str(ledger))

def test_get_dome_posture(service):
    posture = service.get_dome_posture()
    assert posture["status"] == "STRATOSPHERIC_PERSISTENT_WATCH_ACTIVE"
    assert posture["operating_altitude_ft"] >= 60000.0
    assert posture["active_haps_airships"] >= 10
    assert posture["coverage_aperture_sq_km"] > 0

def test_get_platforms(service):
    platforms = service.get_platforms()
    assert len(platforms) >= 4
    first = platforms[0]
    assert "platform_id" in first
    assert "callsign" in first
    assert first["status"] == "STATION_KEEPING_OPTIMAL"

def test_task_haps_orbit(service):
    res = service.task_haps_orbit(
        platform_id="haps-station-alpha-va",
        target_corridor="Ashburn Hyperscale East Coast Corridor"
    )
    assert res["success"] is True
    assert res["status"] == "HAPS_ORBIT_RECONNAISSANCE_LOCKED"
    assert res["platform_id"] == "haps-station-alpha-va"
    assert "receipt_id" in res
