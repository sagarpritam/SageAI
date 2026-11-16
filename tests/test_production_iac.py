"""
Unit Tests for Production Kubernetes Helm Chart and Terraform Multi-Cloud IaC.
"""

import os
import yaml

WORKSPACE_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
HELM_DIR = os.path.join(WORKSPACE_ROOT, "deploy", "helm", "sageai")
TERRAFORM_DIR = os.path.join(WORKSPACE_ROOT, "deploy", "terraform")


def test_helm_chart_metadata():
    chart_file = os.path.join(HELM_DIR, "Chart.yaml")
    assert os.path.exists(chart_file)
    with open(chart_file, "r", encoding="utf-8") as f:
        data = yaml.safe_load(f)
    assert data["name"] == "sageai"
    assert data["version"] == "8.7.0"
    assert data["appVersion"] == "8.7.0"


def test_helm_values_security_hardening():
    values_file = os.path.join(HELM_DIR, "values.yaml")
    assert os.path.exists(values_file)
    with open(values_file, "r", encoding="utf-8") as f:
        val = yaml.safe_load(f)

    # Backend security context
    b_sec = val["backend"]["securityContext"]
    assert b_sec["runAsNonRoot"] is True
    assert b_sec["readOnlyRootFilesystem"] is True
    assert "ALL" in b_sec["capabilities"]["drop"]

    # Frontend security context
    f_sec = val["frontend"]["securityContext"]
    assert f_sec["runAsNonRoot"] is True
    assert f_sec["readOnlyRootFilesystem"] is True

    # Zero-Egress NetworkPolicy
    assert val["networkPolicy"]["enabled"] is True
    assert val["networkPolicy"]["zeroEgressStrict"] is True

    # Istio PQC
    assert val["istio"]["enabled"] is True
    assert "Kyber768" in val["global"]["pqcCipherSuites"]

    # KEDA autoscaler
    assert val["keda"]["enabled"] is True
    assert val["keda"]["minReplicaCount"] >= 3
    assert val["keda"]["maxReplicaCount"] <= 25


def test_helm_templates_present():
    templates_dir = os.path.join(HELM_DIR, "templates")
    expected = [
        "deployment.yaml",
        "frontend-deployment.yaml",
        "service.yaml",
        "network-policy.yaml",
        "istio-gateway.yaml",
        "keda-autoscaler.yaml",
        "serviceaccount.yaml",
    ]
    for tmpl in expected:
        path = os.path.join(templates_dir, tmpl)
        assert os.path.isfile(path), f"Missing {tmpl}"
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
            assert len(content) > 10


def test_terraform_files_syntax():
    files = ["main.tf", "variables.tf", "outputs.tf", "terraform.tfvars.example"]
    for tf in files:
        p = os.path.join(TERRAFORM_DIR, tf)
        assert os.path.isfile(p), f"Missing {tf}"
        with open(p, "r", encoding="utf-8") as f:
            content = f.read()
            assert "variable" in content or "terraform" in content or "output" in content or "=" in content

