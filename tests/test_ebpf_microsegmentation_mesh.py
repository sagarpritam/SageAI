"""Tests for Autonomous Kernel eBPF Zero-Trust Microsegmentation & WireGuard mTLS Mesh."""

import pytest
from httpx import AsyncClient, ASGITransport
from app.main import app
from app.services.security.ebpf_microsegmentation_mesh import ebpf_mesh_service


@pytest.mark.asyncio
async def test_get_ebpf_workloads():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        res = await client.get("/api/security/ebpf-mesh/workloads")
        assert res.status_code == 200
        data = res.json()
        assert len(data) >= 5
        assert any("spiffe://" in w["spiffe_id"] for w in data)
        assert any(w["pod_id"] == "pod-adversary-canary-6f11c" for w in data)


@pytest.mark.asyncio
async def test_get_ebpf_metrics():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        res = await client.get("/api/security/ebpf-mesh/metrics")
        assert res.status_code == 200
        metrics = res.json()
        assert metrics["total_workload_pods"] == 5
        assert metrics["spiffe_attestation_rate_pct"] == 100.0
        assert metrics["mesh_status"] == "ACTIVE_KERNEL_ENFORCING"
        assert metrics["packet_inspection_overhead_ns"] < 25.0


@pytest.mark.asyncio
async def test_isolate_compromised_pod():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        res = await client.post(
            "/api/security/ebpf-mesh/isolate",
            json={"pod_id": "pod-adversary-canary-6f11c", "reason": "LATERAL_SCAN_DETECTED"},
        )
        assert res.status_code == 200
        payload = res.json()
        assert payload["status"] == "SUCCESS"
        receipt = payload["receipt"]
        assert receipt["pod_id"] == "pod-adversary-canary-6f11c"
        assert receipt["action"] == "KERNEL_CGROUP_REJECT_ALL_ENFORCED"
        assert receipt["status"] == "POD_QUARANTINED_SUCCESSFULLY"
        assert "merkle_seal" in receipt
