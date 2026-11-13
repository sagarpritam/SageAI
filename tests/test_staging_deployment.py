"""
Unit Tests for Multi-Region Staging Deployment & Observability Configuration.
"""

import os
import yaml
from fastapi.testclient import TestClient

from app.main import app
from app.core.security import get_current_user

client = TestClient(app)


def test_cloudrun_staging_manifests():
    root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    us_manifest = os.path.join(root, "deploy", "cloudrun", "service-us-central1.yaml")
    eu_manifest = os.path.join(root, "deploy", "cloudrun", "service-europe-west1.yaml")
    split_manifest = os.path.join(root, "deploy", "cloudrun", "traffic-split.yaml")

    assert os.path.isfile(us_manifest)
    assert os.path.isfile(eu_manifest)
    assert os.path.isfile(split_manifest)

    with open(us_manifest, "r", encoding="utf-8") as f:
        us_data = yaml.safe_load(f)
        assert us_data["metadata"]["name"] == "sageai-backend-us"
        assert us_data["spec"]["template"]["spec"]["containers"][0]["ports"][0]["containerPort"] == 8000

    with open(eu_manifest, "r", encoding="utf-8") as f:
        eu_data = yaml.safe_load(f)
        assert eu_data["metadata"]["name"] == "sageai-backend-eu"
        assert eu_data["spec"]["template"]["spec"]["containers"][0]["ports"][0]["containerPort"] == 8000


def test_prometheus_and_grafana_configs():
    root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    prom_path = os.path.join(root, "docker", "prometheus.yml")
    grafana_path = os.path.join(root, "docker", "grafana-dashboard-sageai.json")
    staging_compose = os.path.join(root, "docker-compose.staging.yml")

    assert os.path.isfile(prom_path)
    assert os.path.isfile(grafana_path)
    assert os.path.isfile(staging_compose)

    with open(prom_path, "r", encoding="utf-8") as f:
        prom_data = yaml.safe_load(f)
        assert "scrape_configs" in prom_data
        jobs = [sc["job_name"] for sc in prom_data["scrape_configs"]]
        assert "sageai-backend" in jobs

    with open(staging_compose, "r", encoding="utf-8") as f:
        compose_data = yaml.safe_load(f)
        assert "services" in compose_data
        services = compose_data["services"]
        assert "backend" in services
        assert "frontend" in services
        assert "prometheus" in services
        assert "grafana" in services


def test_fastapi_prometheus_metrics_endpoint():
    res = client.get("/metrics")
    assert res.status_code == 200
    assert len(res.text) > 50
    assert "# HELP" in res.text or "# TYPE" in res.text or "python_gc" in res.text or "http" in res.text


def test_staging_health_and_authenticated_metrics():
    res = client.get("/health")
    assert res.status_code == 200
    assert res.json()["status"] == "healthy"

    def override_user():
        return {"id": "test-sre", "role": "admin", "email": "sre@sageai.local"}

    app.dependency_overrides[get_current_user] = override_user
    try:
        caps = client.get("/security/enterprise-capabilities")
        assert caps.status_code == 200
        assert "capabilities" in caps.json()
    finally:
        app.dependency_overrides.pop(get_current_user, None)

