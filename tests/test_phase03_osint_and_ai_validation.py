"""Phase 3 tests: OSINT attribution, deduplication, and schema-validated advisory AI."""

from unittest.mock import AsyncMock, MagicMock, patch

import pytest
from pydantic import ValidationError

from app.agents.analyzer import (
    AnalyzedFinding,
    AnalyzerResponse,
    analyze_findings,
    deduplicate_findings,
)
from app.services.scanner_service import run_all_scans


def test_deduplicate_findings_merges_sources_and_keeps_max_severity():
    raw = [
        {
            "type": "Missing Security Headers",
            "description": "CSP header missing",
            "severity": "Low",
            "source": "http_scanner",
        },
        {
            "type": "Missing Security Headers",
            "description": "CSP header missing",
            "severity": "Medium",
            "source": "mozilla_observatory",
        },
    ]
    deduped = deduplicate_findings(raw)
    assert len(deduped) == 1
    assert deduped[0]["severity"] == "Medium"
    assert deduped[0]["sources"] == ["http_scanner", "mozilla_observatory"]


def test_analyzed_finding_schema_validation():
    with pytest.raises(ValidationError):
        AnalyzedFinding(
            index=0,
            name="Test",
            severity="High",
            priority=99,  # Out of 1..10 range
            reason="Test",
        )


def test_analyze_findings_preserves_evidence_and_marks_advisory():
    raw = [
        {
            "type": "SQL Injection",
            "description": "SQL error observed",
            "severity": "Critical",
            "evidence": "GET /?id=1' -> syntax error",
            "source": "http_scanner",
        },
        {
            "type": "Open Port",
            "description": "Port 443 open",
            "severity": "Info",
            "source": "port_scanner",
        },
    ]

    # LLM returns index 0 only; index 1 should still receive deterministic fallback
    llm_resp = AnalyzerResponse(
        findings=[
            AnalyzedFinding(
                index=0,
                name="SQL Injection",
                severity="Critical",
                priority=10,
                reason="Confirmed error-based SQLi indicator.",
                advisory_remediation="Use parameterized queries.",
            )
        ]
    )

    with patch("app.agents.analyzer.call_llm", return_value=llm_resp):
        analyzed = analyze_findings(raw)

    assert len(analyzed) == 2
    first = analyzed[0]
    assert first["advisory"] is True
    assert "advisory" in first["advisory_notice"].lower()
    assert first["evidence"] == "GET /?id=1' -> syntax error"
    assert first["evidence_preserved"] is True
    assert first["recommendation"] == "Use parameterized queries."

    second = analyzed[1]
    assert second["advisory"] is True
    assert second["priority"] == 1


@pytest.mark.asyncio
async def test_run_all_scans_osint_attribution_and_partial_failure_resilience():
    mock_client = MagicMock()
    mock_client.__aenter__ = AsyncMock(return_value=mock_client)
    mock_client.__aexit__ = AsyncMock(return_value=None)
    mock_client.head = AsyncMock(return_value=MagicMock(headers={"server": "nginx"}))

    with (
        patch(
            "app.services.scanner_service.check_security_headers",
            new=AsyncMock(
                return_value={
                    "type": "Missing Security Headers",
                    "description": "Missing CSP",
                    "severity": "Medium",
                }
            ),
        ),
        patch(
            "app.services.scanner_service.create_safe_async_client",
            return_value=mock_client,
        ),
        patch("app.services.ssl_scanner.scan_ssl", return_value=[]),
        patch("app.services.port_scanner.scan_ports", return_value=[]),
        patch("app.services.dns_scanner.scan_dns", return_value=[]),
        patch(
            "app.services.shodan_client.lookup_ip",
            new=AsyncMock(side_effect=RuntimeError("Shodan rate limited")),
        ),
        patch(
            "app.services.crtsh_client.search_certificates",
            new=AsyncMock(
                return_value=[
                    {
                        "type": "Certificate Transparency",
                        "description": "Subdomain found",
                        "severity": "Info",
                    }
                ]
            ),
        ),
        patch(
            "app.services.observatory_client.analyze_site",
            new=AsyncMock(return_value=[]),
        ),
        patch(
            "app.services.virustotal_client.check_url_reputation",
            new=AsyncMock(return_value=[]),
        ),
        patch(
            "app.services.nvd_client.check_server_cves",
            new=AsyncMock(return_value=[]),
        ),
        patch(
            "app.services.intelligence.censys_intel.censys_scan",
            new=AsyncMock(return_value=[]),
        ),
        patch(
            "app.services.intelligence.phishstats_intel.phishstats_scan",
            new=AsyncMock(return_value=[]),
        ),
        patch(
            "app.services.intelligence.breach_intel.breach_scan",
            new=AsyncMock(return_value={}),
        ),
        patch(
            "app.services.intelligence.recon_ng_intel.recon_ng_scan",
            new=AsyncMock(return_value=[]),
        ),
        patch(
            "app.services.intelligence.spiderfoot_intel.spiderfoot_scan",
            new=AsyncMock(return_value=[]),
        ),
        patch(
            "app.services.intelligence.urlhaus_intel.urlhaus_scan",
            new=AsyncMock(return_value=[]),
        ),
        patch(
            "app.services.intelligence.intelx_intel.intelx_search",
            new=AsyncMock(return_value=[]),
        ),
        patch(
            "app.services.intelligence.darkweb_intel.darkweb_search",
            new=AsyncMock(return_value=[]),
        ),
    ):
        findings = await run_all_scans("https://example.com")

    assert len(findings) == 2
    probe = next(f for f in findings if f["type"] == "Missing Security Headers")
    assert probe["evidence_type"] == "confirmed_probe"
    assert probe["confidence"] == "confirmed"
    assert probe["collected_at"]

    osint = next(f for f in findings if f["type"] == "Certificate Transparency")
    assert osint["source"] == "crtsh"
    assert osint["evidence_type"] == "osint_enrichment"
    assert osint["confidence"] == "inferred"
    assert osint["osint_coverage"] == "12/13"
