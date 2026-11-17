"""
Unit tests for Dynamic Multi-Cloud Geo-Distributed Kubernetes Anycast Ingress & Autonomous Fleet Balancer
"""

import pytest
from app.services.infrastructure.k8s_fleet_balancer import k8s_fleet_service


def test_k8s_fleet_telemetry():
    telemetry = k8s_fleet_service.get_telemetry()
    assert isinstance(telemetry, dict)
    assert telemetry.get("total_clusters", 0) >= 12
    assert telemetry.get("healthy_clusters", 0) >= 12
    assert telemetry.get("ingress_mean_latency_ms", 0) < 20.0
    assert "Cilium" in telemetry.get("fleet_orchestrator", "")


def test_k8s_fleet_clusters():
    clusters = k8s_fleet_service.get_clusters()
    assert isinstance(clusters, list)
    assert len(clusters) >= 4
    first = clusters[0]
    assert "cluster_id" in first
    assert "cloud_provider" in first
    assert "traffic_weight_pct" in first
    assert first["cilium_mesh_connected"] is True


def test_k8s_fleet_rebalance():
    receipt = k8s_fleet_service.rebalance_fleet(strategy="DYNAMIC_LATENCY_COST_BALANCED")
    assert receipt["status"] == "CONVERGED_SUB_15MS"
    assert receipt["clusters_updated"] >= 4
    assert "receipt_id" in receipt
    assert "audit_trail_signature" in receipt
