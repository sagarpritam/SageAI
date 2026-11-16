"""
Pytest suite for SageAI Automated eBPF Kernel Policy Generator.
Tests synthesis of C/eBPF XDP programs from AST diffs, bytecode verification, and FastAPI routes.
"""

import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.services.network.ebpf_policy_generator import (
    ebpf_policy_generator,
    EbpfPolicyGenerator,
)


@pytest.fixture
def client():
    return TestClient(app)


def test_ebpf_policy_service_synthesis():
    """Test eBPF policy synthesis service directly from AST diff."""
    service = EbpfPolicyGenerator()
    policies = service.list_policies()
    assert len(policies) >= 2

    # Synthesize SSRF clamp policy
    ssrf_diff = (
        "--- a/services/payment.py\n"
        "+++ b/services/payment.py\n"
        "@@ -10,3 +10,4 @@\n"
        "+from urllib.parse import urlparse\n"
        "+if '169.254' in target_url: raise SSRFException('Blocked')\n"
    )
    pol = service.synthesize_policy_from_ast_diff(
        diff_text=ssrf_diff,
        target_endpoint="/api/v1/checkout",
        vector_type="IMDS_SSRF",
    )
    assert pol["policy_id"].startswith("BPF-POL-")
    assert "0xA9FE0000" in pol["c_source_code"]
    assert pol["verifier_status"] == "VERIFIED_SAFE"
    assert pol["instruction_count"] > 0
    assert pol["attached"] is True
    assert pol["merkle_record_hash"] is not None

    # Synthesize reverse shell clamp policy
    cmd_diff = (
        "--- a/cmd.py\n"
        "+++ b/cmd.py\n"
        "+import shlex, subprocess\n"
        "+subprocess.run(shlex.split(safe_cmd))\n"
    )
    pol_cmd = service.synthesize_policy_from_ast_diff(
        diff_text=cmd_diff,
        target_endpoint="/api/v1/tools/run",
        vector_type="COMMAND_INJECTION",
    )
    assert "4444" in pol_cmd["c_source_code"]
    assert pol_cmd["instruction_count"] == 42


def test_ebpf_fastapi_endpoints(client):
    """Test FastAPI eBPF policy endpoints."""
    # GET /api/network/ebpf-policies/list
    res = client.get("/api/network/ebpf-policies/list")
    assert res.status_code == 200
    data = res.json()
    assert data["total_policies"] >= 2
    assert "policies" in data
    assert data["kernel_hook_mode"] == "XDP_INGRESS_ZERO_COPY"

    # POST /api/network/ebpf-policies/synthesize
    synth_payload = {
        "diff_text": "+if '169.254' in url: raise ValueError('SSRF Blocked')",
        "target_endpoint": "/api/v2/finance/transfer",
        "vector_type": "IMDS_METADATA_SSRF",
        "target_interface": "eth0",
    }
    synth_res = client.post("/api/network/ebpf-policies/synthesize", json=synth_payload)
    assert synth_res.status_code == 200
    synth_data = synth_res.json()
    assert synth_data["status"] == "SYNTHESIZED"
    policy_id = synth_data["policy"]["policy_id"]
    assert "0xA9FE0000" in synth_data["policy"]["c_source_code"]

    # POST /api/network/ebpf-policies/attach
    attach_res = client.post("/api/network/ebpf-policies/attach", json={"policy_id": policy_id})
    assert attach_res.status_code == 200
    attach_data = attach_res.json()
    assert attach_data["status"] == "ATTACHED"
    assert attach_data["policy"]["attached"] is True
