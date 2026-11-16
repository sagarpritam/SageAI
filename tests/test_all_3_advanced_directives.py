"""
Unit & Integration Tests for All 3 Advanced Directives:
1. Autonomous BGP Anycast Geo-Diverter & IXP Peering
2. LP Automated Quarterly Investor Report Generator
3. Hardware Enclave (Intel SGX / AWS Nitro) Attestation Module
"""

import pytest
from httpx import AsyncClient, ASGITransport
from app.main import app
from app.services.infrastructure.bgp_geo_diverter import bgp_geo_diverter
from app.services.finance.quarterly_investor_report import quarterly_investor_report
from app.services.security.hardware_enclave_attestation import hardware_enclave_engine


@pytest.mark.asyncio
async def test_bgp_geo_diverter_service():
    """Verify BGP transit listing, automatic IXP divert, and route restoration."""
    transits = bgp_geo_diverter.list_transits()
    assert len(transits) == 5
    asns = [t["asn"] for t in transits]
    assert 174 in asns
    assert 3356 in asns

    status = bgp_geo_diverter.get_status()
    assert status["convergence_sla_ceiling_ms"] == 35.0
    assert status["divert_sla_met"] is True

    # Trigger divert
    res = bgp_geo_diverter.trigger_divert("TRANSIT-AS174-COGENT", reason="Simulated Jitter Spike")
    assert res["status"] == "DIVERTED_SUCCESS"
    assert res["event"]["convergence_time_ms"] <= 35.0
    assert res["event"]["merkle_record_hash"] is not None

    # Restore transit
    rest_res = bgp_geo_diverter.restore_transit("TRANSIT-AS174-COGENT")
    assert rest_res["status"] == "RESTORED_OPTIMAL"
    assert rest_res["transit"]["health_status"] == "OPTIMAL"


@pytest.mark.asyncio
async def test_quarterly_investor_report_service():
    """Verify financial KPI aggregation, markdown letter generation, and cryptographic sealing."""
    metrics = quarterly_investor_report.get_metrics()
    assert metrics["arr_usd"] == 3840000.0
    assert metrics["yoy_growth_pct"] == 142.0
    assert metrics["runway_months"] == 32
    assert metrics["sla_uptime_pct"] == 99.999

    report = quarterly_investor_report.generate_report("Q4", 2026)
    assert report["report_id"].startswith("LP-REPORT-Q4-2026-")
    assert "Institutional Shareholder Letter" in report["markdown_letter"]
    assert report["merkle_record_seal"] is not None
    assert report["status"] == "SEALED_AND_PUBLISHED"

    latest = quarterly_investor_report.get_latest_report()
    assert latest["report_id"] == report["report_id"]


@pytest.mark.asyncio
async def test_hardware_enclave_service():
    """Verify hardware enclave node roster, confidential computing metrics, and remote attestation."""
    nodes = hardware_enclave_engine.list_nodes()
    assert len(nodes) == 5
    types = [n["enclave_type"] for n in nodes]
    assert "INTEL_SGX" in types
    assert "AWS_NITRO" in types
    assert "AMD_SEV_SNP" in types

    metrics = hardware_enclave_engine.get_metrics()
    assert metrics["attestation_pass_rate_pct"] == 100.0
    assert metrics["key_leakage_events"] == 0

    # Run remote attestation
    attest_res = hardware_enclave_engine.run_attestation("ENCLAVE-SGX-US-EAST")
    assert attest_res["status"] == "ATTESTATION_PASSED"
    receipt = attest_res["receipt"]
    assert receipt["pcr0_verified"] is not None
    assert receipt["quote_signature"] is not None
    assert receipt["verification_latency_ms"] < 25.0


@pytest.mark.asyncio
async def test_fastapi_endpoints_advanced_3():
    """Verify FastAPI routes for all 3 advanced directives using AsyncClient."""
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        # 1. BGP Geo-Diverter Routes
        r1 = await ac.get("/api/infrastructure/geo-diverter/transits")
        assert r1.status_code == 200
        assert len(r1.json()) == 5

        r2 = await ac.get("/api/infrastructure/geo-diverter/status")
        assert r2.status_code == 200
        assert r2.json()["convergence_sla_ceiling_ms"] == 35.0

        r3 = await ac.post("/api/infrastructure/geo-diverter/trigger-divert", json={
            "transit_id": "TRANSIT-AS3356-LUMEN",
            "reason": "Transit jitter spike"
        })
        assert r3.status_code == 200
        assert r3.json()["status"] == "DIVERTED_SUCCESS"

        r4 = await ac.post("/api/infrastructure/geo-diverter/restore", json={
            "transit_id": "TRANSIT-AS3356-LUMEN"
        })
        assert r4.status_code == 200
        assert r4.json()["status"] == "RESTORED_OPTIMAL"

        # 2. Quarterly Investor Report Routes
        r5 = await ac.get("/api/finance/quarterly-report/metrics")
        assert r5.status_code == 200
        assert r5.json()["arr_usd"] == 3840000.0

        r6 = await ac.get("/api/finance/quarterly-report/latest")
        assert r6.status_code == 200
        assert "financial_summary" in r6.json()

        r7 = await ac.post("/api/finance/quarterly-report/generate", json={
            "quarter": "Q4",
            "fiscal_year": 2026
        })
        assert r7.status_code == 200
        assert r7.json()["status"] == "SEALED_AND_PUBLISHED"

        # 3. Hardware Enclave Routes
        r8 = await ac.get("/api/security/hardware-enclave/nodes")
        assert r8.status_code == 200
        assert len(r8.json()) == 5

        r9 = await ac.get("/api/security/hardware-enclave/metrics")
        assert r9.status_code == 200
        assert r9.json()["attestation_pass_rate_pct"] == 100.0

        r10 = await ac.post("/api/security/hardware-enclave/attest", json={
            "node_id": "ENCLAVE-NITRO-EU-WEST"
        })
        assert r10.status_code == 200
        assert r10.json()["status"] == "ATTESTATION_PASSED"
