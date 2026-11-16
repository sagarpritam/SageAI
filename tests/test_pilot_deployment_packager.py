"""
Pytest suite for SageAI Live Customer Pilot Deployment Packager.
Tests deployment package generation (Helm, Compose, DaemonSet, OCI), sensor heartbeat verification, and FastAPI routes.
"""

import os
import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.services.deployment.pilot_deployment_packager import (
    pilot_deployment_packager,
    PilotDeploymentPackager,
    DEPLOYMENTS_DIR,
)


@pytest.fixture
def client():
    return TestClient(app)


def test_pilot_deployment_service():
    """Verify deployment packages for all 4 enterprise customers."""
    service = PilotDeploymentPackager()
    kits = service.list_deployment_kits()
    assert len(kits) == 4

    # Verify Apex Helm Chart package
    apex = service.get_deployment_kit("LEAD-APEX-01")
    assert apex is not None
    assert apex["deployment_type"] == "HELM_CHART"
    assert "apex-helm-values.yaml" in apex["config_filename"]
    assert os.path.exists(os.path.join(DEPLOYMENTS_DIR, "apex-helm-values.yaml"))

    # Verify Nexus Docker Compose package
    nexus = service.get_deployment_kit("LEAD-NEXUS-02")
    assert nexus["deployment_type"] == "DOCKER_COMPOSE"

    # Verify HyperScale DaemonSet package
    hyper = service.get_deployment_kit("LEAD-HYPER-03")
    assert hyper["deployment_type"] == "KUBERNETES_DAEMONSET"

    # Verify Vanguard Airgap package
    vanguard = service.get_deployment_kit("LEAD-VANGUARD-04")
    assert vanguard["deployment_type"] == "AIR_GAPPED_OCI_BUNDLE"

    # Test sensor heartbeat confirmation
    ping_res = service.verify_sensor_heartbeat("LEAD-APEX-01")
    assert ping_res["status"] == "HEARTBEAT_CONFIRMED"
    assert ping_res["sensor_nodes_count"] == 24
    assert ping_res["merkle_record_hash"] is not None


def test_pilot_deployment_fastapi_endpoints(client):
    """Test FastAPI pilot deployment routes."""
    # GET /api/deployment/pilot-kits
    res = client.get("/api/deployment/pilot-kits")
    assert res.status_code == 200
    data = res.json()
    assert data["total_kits"] == 4
    assert len(data["pilot_kits"]) == 4

    # GET /api/deployment/pilot-kits/LEAD-APEX-01/download
    dl_res = client.get("/api/deployment/pilot-kits/LEAD-APEX-01/download")
    assert dl_res.status_code == 200
    assert "apex-helm-values.yaml" in dl_res.headers["content-disposition"]
    assert "licenseToken" in dl_res.text

    # POST /api/deployment/pilot-kits/LEAD-APEX-01/verify-ping
    ping_res = client.post("/api/deployment/pilot-kits/LEAD-APEX-01/verify-ping")
    assert ping_res.status_code == 200
    ping_data = ping_res.json()
    assert ping_data["status"] == "HEARTBEAT_VERIFIED"
    assert ping_data["telemetry"]["company_name"] == "Apex Global Securities"
