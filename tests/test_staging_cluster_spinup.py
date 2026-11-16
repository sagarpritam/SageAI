"""
Pytest Suite for Multi-Cloud Staging Cluster Spin-Up & Infrastructure Orchestrator.
"""

import os
import json
import pytest
from pathlib import Path
from fastapi.testclient import TestClient

from app.main import app
from app.services.infrastructure.cluster_orchestrator import get_cluster_orchestrator

client = TestClient(app)
ROOT_DIR = Path(__file__).resolve().parent.parent


def test_staging_terraform_and_helm_manifests():
    """Verify presence and validity of staging.tfvars and values-staging.yaml."""
    staging_tfvars = ROOT_DIR / "deploy" / "terraform" / "staging.tfvars"
    values_staging = ROOT_DIR / "deploy" / "helm" / "sageai" / "values-staging.yaml"

    assert staging_tfvars.exists(), "staging.tfvars must exist"
    assert values_staging.exists(), "values-staging.yaml must exist"

    with open(staging_tfvars, "r", encoding="utf-8") as f:
        content = f.read()
        assert 'environment           = "staging"' in content
        assert 'gcp_primary_region    = "us-central1"' in content
        assert 'aws_region            = "us-east-1"' in content
        assert 'enable_pqc_istio_mesh = true' in content

    with open(values_staging, "r", encoding="utf-8") as f:
        content = f.read()
        assert "environment: staging" in content
        assert "replicaCount: 1" in content
        assert "zeroEgress: true" in content
        assert "Kyber768" in content


def test_cluster_orchestrator_get_clusters():
    """Verify cluster orchestrator reports HA GKE and EKS clusters."""
    orchestrator = get_cluster_orchestrator()
    clusters = orchestrator.get_clusters()

    assert len(clusters) == 2
    cluster_ids = {c["cluster_id"] for c in clusters}
    assert "sageai-staging-gke" in cluster_ids
    assert "sageai-staging-eks" in cluster_ids

    gke = next(c for c in clusters if c["cluster_id"] == "sageai-staging-gke")
    assert gke["region"] == "us-central1"
    assert "Kyber768" in gke["pqc_tls_suite"]
    assert gke["node_count"] >= 2

    eks = next(c for c in clusters if c["cluster_id"] == "sageai-staging-eks")
    assert eks["region"] == "us-east-1"
    assert "BikeL3" in eks["pqc_tls_suite"]
    assert eks["node_count"] >= 2


def test_cluster_orchestrator_spin_up_and_teardown():
    """Test automated staging spin-up sequence and cluster drain."""
    orchestrator = get_cluster_orchestrator()
    receipt = orchestrator.spin_up_staging(
        target_cloud="DUAL_CLOUD_HA",
        environment="staging",
        enable_pqc=True,
        node_count=2,
    )

    assert receipt["status"] == "STAGING_SPINUP_SUCCESSFUL"
    assert receipt["deployment_id"].startswith("DEPLOY-STAGE-")
    assert len(receipt["steps"]) == 9
    assert receipt["pqc_tls_enforced"] is True
    assert len(receipt["active_endpoints"]) == 3

    # Teardown
    drain_res = orchestrator.teardown_staging("sageai-staging-eks")
    assert drain_res["status"] == "DRAINED_STANDBY"
    assert len(orchestrator.get_cluster("sageai-staging-eks")["active_pods"]) == 0

    # Re-spin up to restore state
    orchestrator.spin_up_staging(target_cloud="AWS", environment="staging")


def test_infrastructure_api_routes():
    """Test FastAPI infrastructure endpoints."""
    # List clusters
    res = client.get("/api/infrastructure/clusters")
    assert res.status_code == 200
    data = res.json()
    assert "clusters" in data
    assert len(data["clusters"]) == 2

    # Cluster detail
    res_detail = client.get("/api/infrastructure/clusters/sageai-staging-gke")
    assert res_detail.status_code == 200
    assert res_detail.json()["cluster_id"] == "sageai-staging-gke"

    # Spin up staging
    spin_res = client.post(
        "/api/infrastructure/spin-up",
        json={"target_cloud": "DUAL_CLOUD_HA", "environment": "staging", "node_count": 2},
    )
    assert spin_res.status_code == 200
    assert spin_res.json()["status"] == "STAGING_SPINUP_SUCCESSFUL"

    # Metrics
    metrics_res = client.get("/api/infrastructure/metrics")
    assert metrics_res.status_code == 200
    metrics = metrics_res.json()
    assert metrics["total_clusters"] == 2
    assert metrics["pqc_handshake_latency_ms"] <= 0.25
    assert metrics["zero_egress_rules_active"] == 42


def test_staging_deployment_report_artifact():
    """Verify generated staging deployment report JSON artifact."""
    report_file = ROOT_DIR / "artifacts" / "SageAI_Staging_Deployment_Report_v8.7.json"
    assert report_file.exists(), "Staging deployment report artifact must exist"

    with open(report_file, "r", encoding="utf-8") as f:
        data = json.load(f)

    assert data["environment"] == "staging"
    assert data["platform_version"] == "v8.7.0"
    assert data["verdict"] == "STAGING_SPINUP_VERIFIED_OPERATIONAL"
    assert "terraform_validation" in data
    assert "helm_validation" in data
    assert len(data["cluster_telemetry"]) == 2
