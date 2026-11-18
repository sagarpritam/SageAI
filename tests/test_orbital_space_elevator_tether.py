from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_orbital_space_elevator_telemetry():
    response = client.get("/api/infrastructure/orbital-space-elevator/telemetry")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "TETHER_DYNAMIC_TENSION_STABLE"
    assert data["tether_length_km"] >= 35000.0
    assert data["tensile_strength_gigapascals"] >= 100.0
    assert data["payload_capacity_tons_per_day"] >= 300.0
    assert data["cost_reduction_over_rocketry_pct"] >= 90.0


def test_orbital_space_elevator_climbers():
    response = client.get("/api/infrastructure/orbital-space-elevator/climbers")
    assert response.status_code == 200
    climbers = response.json()
    assert isinstance(climbers, list)
    assert len(climbers) >= 4
    first = climbers[0]
    assert "climber_id" in first
    assert "altitude_km" in first
    assert "payload_tons" in first


def test_orbital_space_elevator_hoist():
    response = client.post(
        "/api/infrastructure/orbital-space-elevator/hoist-payload",
        json={
            "climber_id": "climber-maglev-hyperion-01",
            "payload_tons": 85.0,
            "destination": "Geostationary Apex Anchor (35,786 km)",
        },
    )
    assert response.status_code == 200
    receipt = response.json()
    assert receipt["success"] is True
    assert receipt["status"] == "ORBITAL_PAYLOAD_HOISTED"
    assert "ELEV-HOIST-" in receipt["receipt_id"]
    assert receipt["payload_metric_tons"] == 85.0
