import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.services.infrastructure.shkadov_stellar_thruster import ShkadovStellarThrusterService

client = TestClient(app)


def test_shkadov_service():
    service = ShkadovStellarThrusterService()
    telemetry = service.get_telemetry()
    assert telemetry["thruster_system_id"] == "shkadov-thruster-sol-01"
    assert telemetry["net_directional_thrust_newtons"] >= 1.0e9
    assert telemetry["heliocentric_orbital_radius_au"] == 0.45

    mirrors = service.list_mirrors()
    assert len(mirrors) >= 4

    receipt = service.modulate_thrust(mirror_id="mirror-helios-north-01", duration_hours=72.0)
    assert receipt["success"] is True
    assert receipt["status"] == "STELLAR_THRUST_VECTOR_MODULATED"
    assert receipt["thrust_output_meganewtons"] >= 400.0


def test_shkadov_api_endpoints():
    res_tel = client.get("/api/infrastructure/shkadov-thruster/telemetry")
    assert res_tel.status_code == 200
    assert res_tel.json()["thruster_system_id"] == "shkadov-thruster-sol-01"

    res_mir = client.get("/api/infrastructure/shkadov-thruster/mirrors")
    assert res_mir.status_code == 200
    assert len(res_mir.json()) >= 4

    res_mod = client.post(
        "/api/infrastructure/shkadov-thruster/modulate-thrust",
        json={"mirror_id": "mirror-helios-north-01", "duration_hours": 72.0},
    )
    assert res_mod.status_code == 200
    data_mod = res_mod.json()
    assert data_mod["success"] is True
    assert data_mod["status"] == "STELLAR_THRUST_VECTOR_MODULATED"
