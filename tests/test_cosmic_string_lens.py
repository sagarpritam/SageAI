import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.services.infrastructure.cosmic_string_lens import CosmicStringLensService

client = TestClient(app)


def test_cosmic_string_lens_service():
    service = CosmicStringLensService()
    telemetry = service.get_lens_telemetry()
    assert telemetry["lens_grid_id"] == "CSLG-TOPOLOGICAL-01"
    assert telemetry["angular_magnification_factor"] >= 400.0
    assert telemetry["shear_detection_sensitivity_pct"] >= 99.9

    nodes = service.get_lensing_nodes()
    assert len(nodes) >= 4

    receipt = service.map_spacetime_shear(
        node_id="CSLG-NODE-ALPHA",
        target_quasar="3C 273 Relativistic Jet Ingress",
        deflection_arcsec=2.18,
    )
    assert receipt["event_id"].startswith("SHR-CSLG-")
    assert receipt["status"] == "SHEAR_MAPPED_CONFIRMED"
    assert receipt["deflection_arcsec"] == 2.18


def test_cosmic_string_lens_api_endpoints():
    res_tel = client.get("/api/infrastructure/cosmic-string-lens/telemetry")
    assert res_tel.status_code == 200
    assert res_tel.json()["lens_grid_id"] == "CSLG-TOPOLOGICAL-01"

    res_nodes = client.get("/api/infrastructure/cosmic-string-lens/nodes")
    assert res_nodes.status_code == 200
    assert len(res_nodes.json()) >= 4

    res_map = client.post(
        "/api/infrastructure/cosmic-string-lens/map-shear",
        json={
            "node_id": "CSLG-NODE-ALPHA",
            "target_quasar": "3C 273 Relativistic Jet Ingress",
            "deflection_arcsec": 2.25,
        },
    )
    assert res_map.status_code == 200
    data = res_map.json()
    assert data["event_id"].startswith("SHR-CSLG-")
    assert data["status"] == "SHEAR_MAPPED_CONFIRMED"
