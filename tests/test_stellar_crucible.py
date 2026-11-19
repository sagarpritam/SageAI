import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.services.infrastructure.stellar_crucible import StellarCrucibleService

client = TestClient(app)


def test_stellar_crucible_service():
    service = StellarCrucibleService()
    telemetry = service.get_crucible_telemetry()
    assert telemetry["crucible_id"] == "CRUCIBLE-ORION-KL-01"
    assert telemetry["nucleosynthesis_efficiency_pct"] >= 99.0
    assert telemetry["core_confinement_field_tesla"] >= 8000.0

    cores = service.get_protostellar_cores()
    assert len(cores) >= 4

    receipt = service.trigger_stellar_ignition(
        core_id="CORE-OMC1-ALPHA",
        deuterium_feed_rate_kg_sec=450.0,
        confinement_field_tesla=8500.0,
    )
    assert receipt["ignition_id"].startswith("IGN-OMC1-")
    assert receipt["status"] == "IGNITION_CONFIRMED"
    assert receipt["deuterium_feed_rate_kg_sec"] == 450.0


def test_stellar_crucible_api_endpoints():
    res_tel = client.get("/api/infrastructure/stellar-crucible/telemetry")
    assert res_tel.status_code == 200
    assert res_tel.json()["crucible_id"] == "CRUCIBLE-ORION-KL-01"

    res_cores = client.get("/api/infrastructure/stellar-crucible/cores")
    assert res_cores.status_code == 200
    assert len(res_cores.json()) >= 4

    res_ign = client.post(
        "/api/infrastructure/stellar-crucible/ignite",
        json={
            "core_id": "CORE-OMC1-ALPHA",
            "deuterium_feed_rate_kg_sec": 300.0,
            "confinement_field_tesla": 8200.0,
        },
    )
    assert res_ign.status_code == 200
    data = res_ign.json()
    assert data["ignition_id"].startswith("IGN-OMC1-")
    assert data["status"] == "IGNITION_CONFIRMED"
