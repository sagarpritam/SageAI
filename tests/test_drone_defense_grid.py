import pytest
from app.services.security.drone_defense_grid import DroneDefenseGridService

def test_drone_defense_posture():
    service = DroneDefenseGridService()
    posture = service.get_defense_posture()
    assert posture["grid_id"] == "drone-kinetic-rf-grid-01"
    assert posture["status"] == "AIRSPACE_DEFENSE_ACTIVE"
    assert posture["total_sensor_turrets"] >= 16
    assert posture["kinetic_interceptor_drones"] >= 8
    assert posture["airspace_interdiction_rate_pct"] > 99.0
    assert "AESA" in posture["radar_detection_band"]

def test_drone_defense_perimeters():
    service = DroneDefenseGridService()
    perims = service.get_perimeters()
    assert len(perims) >= 4
    p_ids = [p["perimeter_id"] for p in perims]
    assert "perim-ashburn-core" in p_ids
    assert "perim-frankfurt-metro" in p_ids
    assert all("AIRSPACE" in p["status"] for p in perims)

def test_neutralize_drone_target():
    service = DroneDefenseGridService()
    receipt = service.neutralize_drone_target(perimeter_id="perim-ashburn-core")
    assert receipt["success"] is True
    assert receipt["receipt_id"].startswith("DRN-INTCP-")
    assert receipt["perimeter_id"] == "perim-ashburn-core"
    assert receipt["status"] == "TARGET_NEUTRALIZED_SECURE"
