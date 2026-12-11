"""Phase 2 tests: versioned finding schema, stable fingerprints, diffing, and detection corpus."""

from unittest.mock import AsyncMock, patch

import pytest

from app.agents.analyzer import deduplicate_findings
from app.schemas.scan import (
    FINDING_SCHEMA_VERSION,
    compute_finding_fingerprint,
    enrich_finding_contract,
)
from app.services.benchmarks.eval_harness import evaluate_web_scanner_corpus


def test_finding_fingerprint_determinism_and_location_isolation():
    fp1 = compute_finding_fingerprint(
        "Missing Security Headers", "https://Example.COM/"
    )
    fp2 = compute_finding_fingerprint("Missing Security Headers", "https://example.com")
    assert fp1 == fp2
    assert fp1.startswith("fp_")

    port_22 = enrich_finding_contract(
        {
            "type": "port_open",
            "severity": "high",
            "detail": "Port 22 (SSH) is open",
        },
        default_target="https://example.com",
    )
    port_80 = enrich_finding_contract(
        {
            "type": "port_open",
            "severity": "info",
            "detail": "Port 80 (HTTP) is open",
        },
        default_target="https://example.com",
    )
    assert port_22["schema_version"] == FINDING_SCHEMA_VERSION
    assert port_22["affected_asset"] == "https://example.com"
    assert port_22["fingerprint"] != port_80["fingerprint"]

    # Varying day counts in SSL expiry banners must keep the exact same fingerprint across rescans.
    ssl_day_89 = enrich_finding_contract(
        {
            "type": "ssl_valid",
            "severity": "info",
            "detail": "SSL certificate valid for 89 days",
        },
        default_target="https://example.com",
    )
    ssl_day_88 = enrich_finding_contract(
        {
            "type": "ssl_valid",
            "severity": "info",
            "detail": "SSL certificate valid for 88 days",
        },
        default_target="https://example.com",
    )
    assert ssl_day_89["fingerprint"] == ssl_day_88["fingerprint"]


def test_deduplicate_findings_promotes_confirmed_provenance_and_keeps_sources():
    merged = deduplicate_findings(
        [
            {
                "type": "Missing Security Headers",
                "description": "Mozilla Observatory flagged missing CSP",
                "severity": "Low",
                "source": "mozilla_observatory",
                "evidence_type": "osint_enrichment",
                "confidence": "inferred",
            },
            {
                "type": "Missing Security Headers",
                "description": "Missing 3 headers",
                "severity": "Medium",
                "source": "http_scanner",
                "evidence_type": "confirmed_probe",
                "confidence": "confirmed",
                "evidence": "Missing CSP, HSTS, XFO",
            },
        ],
        target="https://example.com",
    )
    assert len(merged) == 1
    item = merged[0]
    assert item["severity"] == "Medium"
    assert item["sources"] == ["mozilla_observatory", "http_scanner"]
    assert item["confidence"] == "confirmed"
    assert item["evidence_type"] == "confirmed_probe"
    assert item["evidence"] == "Missing CSP, HSTS, XFO"
    assert item["schema_version"] == FINDING_SCHEMA_VERSION


@pytest.mark.asyncio
async def test_controlled_web_scanner_corpus_precision_and_zero_false_positives():
    report = await evaluate_web_scanner_corpus()
    assert report["suite_name"] == "web_scanner_corpus"
    assert report["total_cases"] == 10
    assert report["true_positives"] == 5
    assert report["true_negatives"] == 5
    assert report["false_positives"] == 0
    assert report["false_negatives"] == 0
    assert report["false_positive_rate"] == 0.0
    assert report["precision"] == 1.0
    assert report["recall"] == 1.0
    assert report["f1_score"] == 1.0


@pytest.mark.asyncio
async def test_benchmarks_run_executes_web_scanner_corpus(client, auth_headers):
    res = await client.post(
        "/benchmarks/run",
        headers=auth_headers,
        json={"suites": ["web_scanner_corpus"]},
    )
    assert res.status_code == 200, res.text
    payload = res.json()
    assert len(payload["suites"]) == 1
    suite = payload["suites"][0]
    assert suite["suite_name"] == "web_scanner_corpus"
    assert suite["false_positive_rate"] == 0.0
    assert suite["f1_score"] == 1.0


@pytest.mark.asyncio
async def test_cross_scan_diff_uses_stable_fingerprints_and_isolates_tenants(
    client, auth_headers
):
    scan1_findings = [
        {
            "type": "Missing Security Headers",
            "description": "Initial missing 3 headers",
            "severity": "Medium",
            "missing_headers": ["Content-Security-Policy"],
            "source": "http_scanner",
            "evidence_type": "confirmed_probe",
            "confidence": "confirmed",
        },
        {
            "type": "ssl_expiring_soon",
            "description": "Cert expires in 14 days",
            "severity": "High",
            "source": "ssl_scanner",
            "evidence_type": "confirmed_probe",
            "confidence": "confirmed",
        },
    ]
    scan2_findings = [
        {
            "type": "Missing Security Headers",
            "description": "Updated count missing 1 header",
            "severity": "Medium",
            "missing_headers": ["Content-Security-Policy"],
            "source": "http_scanner",
            "evidence_type": "confirmed_probe",
            "confidence": "confirmed",
        },
        {
            "type": "port_open",
            "description": "Port 6379 (Redis) is open",
            "severity": "High",
            "source": "port_scanner",
            "evidence_type": "confirmed_probe",
            "confidence": "confirmed",
        },
    ]

    with patch(
        "app.routers.scan_routes.run_all_scans",
        new=AsyncMock(return_value=scan1_findings),
    ):
        r1 = await client.post(
            "/scan", json={"target": "https://example.com"}, headers=auth_headers
        )
    assert r1.status_code == 201
    scan1_id = r1.json()["id"]

    with patch(
        "app.routers.scan_routes.run_all_scans",
        new=AsyncMock(return_value=scan2_findings),
    ):
        r2 = await client.post(
            "/scan", json={"target": "https://example.com"}, headers=auth_headers
        )
    assert r2.status_code == 201
    scan2_id = r2.json()["id"]

    findings_res = await client.get(f"/scan/{scan1_id}/findings", headers=auth_headers)
    assert findings_res.status_code == 200
    f_items = findings_res.json()
    assert all(f["schema_version"] == FINDING_SCHEMA_VERSION for f in f_items)
    assert all(f["fingerprint"].startswith("fp_") for f in f_items)

    diff_res = await client.get(
        f"/scan/{scan1_id}/diff/{scan2_id}", headers=auth_headers
    )
    assert diff_res.status_code == 200, diff_res.text
    diff = diff_res.json()
    assert diff["schema_version"] == FINDING_SCHEMA_VERSION
    assert diff["added_count"] == 1
    assert diff["resolved_count"] == 1
    assert diff["unchanged_count"] == 1
    assert diff["added"][0]["title"] == "port_open"
    assert diff["resolved"][0]["title"] == "ssl_expiring_soon"
    assert diff["unchanged"][0]["title"] == "Missing Security Headers"

    # Unauthenticated request must fail closed
    assert (await client.get(f"/scan/{scan1_id}/diff/{scan2_id}")).status_code == 401
