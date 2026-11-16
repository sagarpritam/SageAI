"""
Unit & Integration Tests for All 123 Directives:
1. Automated SOC Incident Response Playbook & IR Reports
2. Global Anycast Synthetic Traffic Generator (250k RPS)
3. Institutional Investor LP Data Room & Immutable Audit Dossier
"""

import pytest
from httpx import AsyncClient, ASGITransport
from app.main import app
from app.services.soc.soc_incident_escalation import soc_escalation_engine
from app.services.simulation.synthetic_traffic_generator import synthetic_traffic_generator
from app.services.finance.investor_data_room import investor_data_room_engine


@pytest.mark.asyncio
async def test_soc_incident_escalation_service():
    """Verify SOC incident listing, escalation dispatch, and NIST IR report generation."""
    incidents = soc_escalation_engine.list_incidents()
    assert len(incidents) >= 2
    assert any(i["severity"] == "CRITICAL" for i in incidents)

    metrics = soc_escalation_engine.get_metrics()
    assert metrics["sla_compliance_pct"] == 100.0
    assert metrics["mean_containment_latency_ms"] <= 15.0

    # Trigger new incident escalation
    new_inc = soc_escalation_engine.trigger_escalation(
        title="POP-APAC-SOUTH DNS Reflection Storm Filtered",
        severity="CRITICAL",
        target_asset="POP-APAC-SOUTH (Singapore / SIN)",
        threat_actor="Lazarus Group",
        mitre_techniques=["T1498.002"],
        containment_latency_ms=9.1,
        ebpf_rule_applied="XDP_DNS_FILTER_V3"
    )
    assert new_inc["incident_id"].startswith("INC-2026-")
    assert new_inc["status"] == "CONTAINED"
    assert new_inc["merkle_record_hash"] is not None
    assert new_inc["slack_broadcast"]["delivered"] is True
    assert new_inc["pagerduty_escalation"]["status"] == "triggered"

    # Generate NIST IR report
    report = soc_escalation_engine.generate_ir_report(new_inc["incident_id"])
    assert report["incident_id"] == new_inc["incident_id"]
    assert "NIST SP 800-61 Rev. 2" in report["compliance_standard"]
    assert "Executive Summary" in report["markdown_report"]


@pytest.mark.asyncio
async def test_synthetic_traffic_generator_service():
    """Verify synthetic load profiles, real-time multi-POP telemetry, and run lifecycle."""
    profiles = synthetic_traffic_generator.get_profiles()
    assert len(profiles) >= 4
    profile_ids = [p["profile_id"] for p in profiles]
    assert "SYN_FLOOD_VOLUMETRIC" in profile_ids
    assert "HTTP2_RAPID_RESET" in profile_ids

    telemetry = synthetic_traffic_generator.get_telemetry()
    assert len(telemetry["pops"]) == 5
    assert telemetry["sla_status"] == "WITHIN_SLA"
    assert telemetry["aggregate_cluster_rps"] > 0

    # Start stress test
    start_res = synthetic_traffic_generator.start_stress_test("SYN_FLOOD_VOLUMETRIC", target_rps=200000, duration_sec=15)
    assert start_res["status"] == "RUNNING"
    assert start_res["test_details"]["target_rps"] == 200000

    # Stop stress test
    stop_res = synthetic_traffic_generator.stop_stress_test()
    assert stop_res["status"] == "COMPLETED"
    assert stop_res["sla_preserved"] is True
    assert stop_res["merkle_record_hash"] is not None


@pytest.mark.asyncio
async def test_investor_data_room_service():
    """Verify Institutional LP Data Room summary, certificates, and Merkle dossier generation."""
    summary = investor_data_room_engine.get_room_summary()
    assert summary["target_raise_usd"] == 6000000.0
    assert summary["pre_money_valuation_usd"] == 42000000.0
    assert summary["post_money_valuation_usd"] == 48000000.0
    assert summary["cap_table_locked"] is True
    assert len(summary["syndicate_members"]) == 4

    certs = investor_data_room_engine.get_certificates()
    assert len(certs) == 5
    cert_ids = [c["cert_id"] for c in certs]
    assert "CERT-DR-2026-SLA" in cert_ids
    assert "CERT-SETTLE-SERIES-A" in cert_ids
    assert "CERT-REDTEAM-EDGE-POP" in cert_ids
    assert "CERT-SOC-IR-NIST" in cert_ids
    assert "CERT-STIX-TAXII-FEED" in cert_ids

    dossier = investor_data_room_engine.generate_audit_dossier()
    assert dossier["merkle_root_seal"] is not None
    assert dossier["corporate_entity"] == "SageAI, Inc. (Delaware C-Corp)"
    assert len(dossier["audit_certificates"]) == 5


@pytest.mark.asyncio
async def test_fastapi_endpoints_all_123():
    """Verify FastAPI routes for all 3 directives using AsyncClient."""
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        # 1. SOC Incidents
        r1 = await ac.get("/api/soc/escalation/incidents")
        assert r1.status_code == 200
        assert isinstance(r1.json(), list)

        r2 = await ac.get("/api/soc/escalation/metrics")
        assert r2.status_code == 200
        assert r2.json()["sla_compliance_pct"] == 100.0

        r3 = await ac.post("/api/soc/escalation/trigger", json={
            "title": "POP-EU-WEST TLS Replay Intercepted",
            "severity": "CRITICAL",
            "target_asset": "POP-EU-WEST (Frankfurt)",
            "threat_actor": "APT-41",
            "mitre_techniques": ["T1563.002"],
            "containment_latency_ms": 10.4,
            "ebpf_rule_applied": "TLS_REPLAY_CLAMP_V2"
        })
        assert r3.status_code == 200
        inc_id = r3.json()["incident_id"]

        r4 = await ac.get(f"/api/soc/escalation/report/{inc_id}")
        assert r4.status_code == 200
        assert r4.json()["incident_id"] == inc_id

        # 2. Synthetic Traffic Generator
        r5 = await ac.get("/api/simulation/traffic-generator/profiles")
        assert r5.status_code == 200
        assert len(r5.json()) >= 4

        r6 = await ac.get("/api/simulation/traffic-generator/telemetry")
        assert r6.status_code == 200
        assert r6.json()["sla_status"] == "WITHIN_SLA"

        r7 = await ac.post("/api/simulation/traffic-generator/start", json={
            "profile_id": "HTTP2_RAPID_RESET",
            "target_rps": 180000,
            "duration_sec": 30
        })
        assert r7.status_code == 200
        assert r7.json()["status"] == "RUNNING"

        r8 = await ac.post("/api/simulation/traffic-generator/stop", json={})
        assert r8.status_code == 200
        assert r8.json()["status"] == "COMPLETED"

        # 3. Investor LP Data Room
        r9 = await ac.get("/api/finance/investor-data-room/summary")
        assert r9.status_code == 200
        assert r9.json()["cap_table_locked"] is True

        r10 = await ac.get("/api/finance/investor-data-room/certificates")
        assert r10.status_code == 200
        assert len(r10.json()) == 5

        r11 = await ac.post("/api/finance/investor-data-room/generate-dossier")
        assert r11.status_code == 200
        assert "merkle_root_seal" in r11.json()
