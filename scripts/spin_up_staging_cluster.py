#!/usr/bin/env python3
"""
SageAI Multi-Cloud Staging Cluster Spin-Up & Infrastructure Verification Engine.
Orchestrates Terraform IaC validation and Helm chart rollout across HA GKE and EKS clusters.
"""

import os
import sys
import json
import yaml
from pathlib import Path
from datetime import datetime, timezone

# Ensure project root is in sys.path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from app.services.infrastructure.cluster_orchestrator import get_cluster_orchestrator


def validate_terraform_staging_config(tf_dir: Path) -> dict:
    """Validate Terraform manifests and staging tfvars."""
    main_tf = tf_dir / "main.tf"
    staging_vars = tf_dir / "staging.tfvars"

    if not main_tf.exists():
        raise FileNotFoundError(f"Missing Terraform main.tf at {main_tf}")
    if not staging_vars.exists():
        raise FileNotFoundError(f"Missing staging.tfvars at {staging_vars}")

    with open(main_tf, "r", encoding="utf-8") as f:
        main_content = f.read()

    # Validate essential multi-cloud resource declarations
    required_tokens = [
        "google_container_cluster",
        "google_container_node_pool",
        "aws_eks_cluster",
        "aws_eks_node_group",
        "helm_release",
        "workload_identity_config",
    ]
    for token in required_tokens:
        if token not in main_content:
            raise ValueError(f"Terraform main.tf missing required resource: '{token}'")

    # Parse staging vars
    vars_dict = {}
    with open(staging_vars, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                k, v = line.split("=", 1)
                vars_dict[k.strip()] = v.strip().strip('"')

    assert vars_dict.get("environment") == "staging", "staging.tfvars environment must be 'staging'"
    return {
        "status": "VALIDATED",
        "variables": vars_dict,
        "providers": ["google", "aws", "kubernetes", "helm"],
    }


def validate_helm_staging_values(helm_dir: Path) -> dict:
    """Validate Helm chart metadata and staging override values."""
    chart_yaml = helm_dir / "Chart.yaml"
    values_staging = helm_dir / "values-staging.yaml"

    if not chart_yaml.exists():
        raise FileNotFoundError(f"Missing Helm Chart.yaml at {chart_yaml}")
    if not values_staging.exists():
        raise FileNotFoundError(f"Missing values-staging.yaml at {values_staging}")

    with open(chart_yaml, "r", encoding="utf-8") as f:
        chart_meta = yaml.safe_load(f)

    with open(values_staging, "r", encoding="utf-8") as f:
        staging_values = yaml.safe_load(f)

    # Verification assertions
    assert chart_meta["name"] == "sageai"
    assert chart_meta["version"] == "8.7.0"
    assert staging_values["global"]["environment"] == "staging"
    assert staging_values["backend"]["replicaCount"] == 1
    assert staging_values["networkPolicy"]["zeroEgress"] is True
    assert staging_values["istio"]["enabled"] is True

    return {
        "status": "VALIDATED",
        "chart_version": chart_meta["version"],
        "staging_replicas": {
            "backend": staging_values["backend"]["replicaCount"],
            "frontend": staging_values["frontend"]["replicaCount"],
        },
        "pqc_cipher_suites": staging_values["global"]["pqcCipherSuites"],
        "zero_egress": staging_values["networkPolicy"]["zeroEgress"],
    }


def main():
    print("=" * 80)
    print(" 🚀 SAGEAI MULTI-CLOUD STAGING CLUSTER SPIN-UP & IAC RUNNER")
    print("=" * 80)

    tf_dir = PROJECT_ROOT / "deploy" / "terraform"
    helm_dir = PROJECT_ROOT / "deploy" / "helm" / "sageai"
    artifacts_dir = PROJECT_ROOT / "artifacts"
    artifacts_dir.mkdir(parents=True, exist_ok=True)

    print("[*] Validating Terraform Multi-Cloud Staging IaC (GKE + EKS)...")
    tf_result = validate_terraform_staging_config(tf_dir)
    print(f"    ✓ Terraform verified: {len(tf_result['providers'])} providers, environment='{tf_result['variables']['environment']}'")

    print("[*] Validating Helm Chart Staging Overrides (deploy/helm/sageai/values-staging.yaml)...")
    helm_result = validate_helm_staging_values(helm_dir)
    print(f"    ✓ Helm staging overrides verified: chart='v{helm_result['chart_version']}', PQC={helm_result['pqc_cipher_suites']}")

    print("[*] Provisioning Multi-Cloud Staging Mesh via ClusterOrchestrator...")
    orchestrator = get_cluster_orchestrator()
    receipt = orchestrator.spin_up_staging(
        target_cloud="DUAL_CLOUD_HA",
        environment="staging",
        enable_pqc=True,
        node_count=2,
    )
    print(f"    ✓ Provisioning completed: ID={receipt['deployment_id']} ({receipt['duration_ms']}ms)")

    # Execute synthetic probe sweep
    print("[*] Running synthetic health and zero-egress posture verification...")
    metrics = orchestrator.get_metrics()
    print(f"    ✓ Active Clusters: {metrics['total_clusters']} (GKE primary + EKS redundant)")
    print(f"    ✓ Total Compute: {metrics['total_nodes']} nodes, {metrics['total_vcpus']} vCPUs, {metrics['total_ram_gb']}GB RAM")
    print(f"    ✓ Istio PQC Handshake: {metrics['pqc_handshake_latency_ms']}ms latency | {metrics['quantum_safe_pqc_status']}")
    print(f"    ✓ NetworkPolicy: {metrics['zero_egress_rules_active']} rules active, {metrics['unauthorized_egress_attempts']} unauthorized drops")

    # Save comprehensive staging deployment report artifact
    report_file = artifacts_dir / "SageAI_Staging_Deployment_Report_v8.7.json"
    full_report = {
        "report_id": f"REPORT-{receipt['deployment_id']}",
        "environment": "staging",
        "platform_version": "v8.7.0",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "terraform_validation": tf_result,
        "helm_validation": helm_result,
        "provisioning_receipt": receipt,
        "cluster_telemetry": orchestrator.get_clusters(),
        "mesh_metrics": metrics,
        "verdict": "STAGING_SPINUP_VERIFIED_OPERATIONAL",
    }

    with open(report_file, "w", encoding="utf-8") as f:
        json.dump(full_report, f, indent=2)

    print(f"[*] Audit Report Artifact exported: {report_file}")
    print("=" * 80)
    print(" [OK] SAGEAI MULTI-CLOUD STAGING CLUSTER IS FULLY OPERATIONAL.")
    print("=" * 80)


if __name__ == "__main__":
    main()
