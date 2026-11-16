"""
Unit & Integration Tests for Automated SOC 2 Type II Real-Time Auditor Observation Room.
"""

import pytest
from httpx import AsyncClient, ASGITransport
from app.main import app
from app.services.compliance.soc2_auditor_room import soc2_auditor_room_engine


@pytest.mark.asyncio
async def test_soc2_auditor_room_service():
    """Verify SOC 2 auditor room summary, control criteria, evidence stream, and attestation issuance."""
    summary = soc2_auditor_room_engine.get_room_summary()
    assert summary["room_id"] == "ROOM-SOC2-AICPA-LIVE-2026"
    assert summary["overall_compliance_score_pct"] >= 99.0
    assert summary["total_controls_monitored"] == 8
    assert summary["observation_posture"] == "ZERO_NON_CONFORMITIES"

    controls = soc2_auditor_room_engine.get_controls()
    assert len(controls) == 8
    ctrl_ids = [c["control_id"] for c in controls]
    assert "CC6.1" in ctrl_ids
    assert "CC6.6" in ctrl_ids
    assert "CC7.1" in ctrl_ids
    assert "CC7.2" in ctrl_ids
    assert "CC7.3" in ctrl_ids
    assert "CC8.1" in ctrl_ids
    assert "A1.2" in ctrl_ids
    assert "PI1.4" in ctrl_ids

    stream = soc2_auditor_room_engine.get_evidence_stream()
    assert len(stream) >= 5
    assert all(e["verification_status"] == "PASS" for e in stream)

    # Issue attestation
    att = soc2_auditor_room_engine.issue_attestation(
        auditor_name="Sarah Jenkins, CPA",
        firm_name="Schellman Compliance LLC",
        notes="All 8 Trust Services Criteria fully observed and verified with zero non-conformities."
    )
    assert att["attestation_id"].startswith("SOC2-TYPE2-ATT-")
    assert att["auditor"]["opinion"] == "UNQUALIFIED_CLEAN_OPINION"
    assert att["merkle_root_seal"] is not None
    assert att["certificate_status"] == "ISSUED_AND_SEALED"


@pytest.mark.asyncio
async def test_soc2_auditor_room_fastapi():
    """Verify FastAPI routes for SOC 2 observation room."""
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        r1 = await ac.get("/api/compliance/soc2-auditor/summary")
        assert r1.status_code == 200
        assert r1.json()["total_controls_monitored"] == 8

        r2 = await ac.get("/api/compliance/soc2-auditor/controls")
        assert r2.status_code == 200
        assert len(r2.json()) == 8

        r3 = await ac.get("/api/compliance/soc2-auditor/evidence-stream")
        assert r3.status_code == 200
        assert len(r3.json()) >= 5

        r4 = await ac.post("/api/compliance/soc2-auditor/issue-attestation", json={
            "auditor_name": "AICPA Senior Auditor",
            "firm_name": "Grant Thornton LLP",
            "notes": "Verified via continuous automated observation harness."
        })
        assert r4.status_code == 200
        assert r4.json()["certificate_status"] == "ISSUED_AND_SEALED"
        assert "merkle_root_seal" in r4.json()
