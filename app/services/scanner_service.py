import contextlib
import logging
import re
from datetime import datetime, timezone
from urllib.parse import quote_plus

import httpx

from app.core.ssrf import SSRFBlockedError, create_safe_async_client
from app.schemas.scan import enrich_finding_contract

logger = logging.getLogger("sageai.scanner")

_SQL_ERROR_PATTERNS: tuple[re.Pattern[str], ...] = (
    re.compile(r"you have an error in your sql syntax", re.IGNORECASE),
    re.compile(r"warning:\s*mysql", re.IGNORECASE),
    re.compile(r"mysqli?_(?:fetch|query|connect|num_rows)", re.IGNORECASE),
    re.compile(r"supplied argument is not a valid mysql", re.IGNORECASE),
    re.compile(r"sqlite3?\.(?:operationalerror|databaseerror|warning)", re.IGNORECASE),
    re.compile(r"sqlite error", re.IGNORECASE),
    re.compile(r"pg_query\(", re.IGNORECASE),
    re.compile(r"pg::syntaxerror", re.IGNORECASE),
    re.compile(r"unterminated quoted string at or near", re.IGNORECASE),
    re.compile(r"unclosed quotation mark after the character string", re.IGNORECASE),
    re.compile(r"quoted string not properly terminated", re.IGNORECASE),
    re.compile(r"ora-\d{4,5}:", re.IGNORECASE),
    re.compile(r"sqlstate\[[0-9a-z]{5}\]", re.IGNORECASE),
    re.compile(r"odbc sql server driver", re.IGNORECASE),
    re.compile(r"microsoft ole db provider for sql server", re.IGNORECASE),
)


@contextlib.asynccontextmanager
async def _managed_http_client(
    client: httpx.AsyncClient | None = None, *, timeout: float = 10.0
):
    if client is not None:
        yield client
    else:
        async with create_safe_async_client(
            timeout=timeout, follow_redirects=True, verify=True
        ) as safe_client:
            yield safe_client


def _append_query_param(target: str, key: str, value: str) -> str:
    sep = "&" if "?" in target else "?"
    return f"{target}{sep}{key}={quote_plus(value)}"


async def check_security_headers(
    target: str, *, client: httpx.AsyncClient | None = None
) -> dict | None:
    """Check for missing security headers on the target URL."""
    try:
        async with _managed_http_client(client, timeout=10.0) as http:
            response = await http.get(target)

        required_headers = [
            "Content-Security-Policy",
            "Strict-Transport-Security",
            "X-Frame-Options",
            "X-Content-Type-Options",
            "X-XSS-Protection",
            "Referrer-Policy",
        ]

        missing = [
            h
            for h in required_headers
            if h.lower() not in {k.lower() for k in response.headers.keys()}
        ]

        if missing:
            return enrich_finding_contract(
                {
                    "type": "Missing Security Headers",
                    "description": f"The target is missing {len(missing)} recommended security headers.",
                    "severity": "Medium",
                    "missing_headers": missing,
                    "source": "http_scanner",
                    "evidence_type": "confirmed_probe",
                    "confidence": "confirmed",
                    "affected_asset": target,
                    "evidence": f"Missing HTTP headers on {target}: {', '.join(missing)}",
                    "recommendation": (
                        "Configure missing HTTP security headers ("
                        + ", ".join(missing)
                        + ") at the application or reverse proxy edge."
                    ),
                },
                default_target=target,
            )
        return None
    except SSRFBlockedError as e:
        logger.warning(f"Blocked unsafe redirect in security header check: {e}")
        return None
    except httpx.RequestError:
        return None


async def test_xss(
    target: str, *, client: httpx.AsyncClient | None = None
) -> dict | None:
    """Test for reflected XSS using baseline comparison to avoid static/escaped false positives."""
    payloads = [
        "<script>alert('xss')</script>",
        '"><img src=x onerror=prompt(1)>',
        "'-prompt(8)-'",
    ]

    try:
        async with _managed_http_client(client, timeout=10.0) as http:
            baseline_resp = await http.get(
                _append_query_param(target, "q", "sageai_benign_probe")
            )
            baseline_text = baseline_resp.text

            for payload in payloads:
                test_url = _append_query_param(target, "q", payload)
                response = await http.get(test_url)

                if payload in response.text and payload not in baseline_text:
                    return enrich_finding_contract(
                        {
                            "type": "Reflected XSS",
                            "description": "The target reflects unsanitized script input back into the HTML response.",
                            "severity": "High",
                            "source": "xss_scanner",
                            "evidence_type": "confirmed_probe",
                            "confidence": "confirmed",
                            "affected_asset": target,
                            "evidence": f"GET {test_url} reflected unescaped payload: {payload}",
                            "recommendation": (
                                "Apply context-aware HTML output encoding and enforce a restrictive Content-Security-Policy."
                            ),
                        },
                        default_target=target,
                    )
    except SSRFBlockedError as e:
        logger.warning(f"Blocked unsafe redirect in XSS test for {target}: {e}")
        return None
    except httpx.RequestError as e:
        logger.warning(f"XSS test failed for {target}: {e}")
        return None
    except Exception as e:
        logger.error(f"Scanner failed in XSS test: {str(e)}")
        return {"error": str(e), "status": "failed", "tool": "xss_scanner"}

    return None


async def test_sqli(
    target: str, *, client: httpx.AsyncClient | None = None
) -> dict | None:
    """Test for error-based SQL injection using baseline diffing and SQL-engine error patterns."""
    payloads = [
        "' OR '1'='1",
        "1' ORDER BY 1--+",
        "1' UNION SELECT NULL--",
        "1; WAITFOR DELAY '0:0:5'",
    ]

    try:
        async with _managed_http_client(client, timeout=10.0) as http:
            baseline_resp = await http.get(_append_query_param(target, "id", "1"))
            baseline_matches = {
                idx
                for idx, pattern in enumerate(_SQL_ERROR_PATTERNS)
                if pattern.search(baseline_resp.text)
            }

            for payload in payloads:
                test_url = _append_query_param(target, "id", payload)
                response = await http.get(test_url)

                for idx, pattern in enumerate(_SQL_ERROR_PATTERNS):
                    if idx in baseline_matches:
                        continue
                    match = pattern.search(response.text)
                    if match:
                        return enrich_finding_contract(
                            {
                                "type": "SQL Injection",
                                "description": "The target returned a database-engine SQL syntax/error signature when probed.",
                                "severity": "Critical",
                                "source": "sqli_scanner",
                                "evidence_type": "confirmed_probe",
                                "confidence": "confirmed",
                                "affected_asset": target,
                                "evidence": f"GET {test_url} matched SQL error signature: {match.group(0)}",
                                "recommendation": (
                                    "Replace string-interpolated SQL with parameterized queries or prepared statements."
                                ),
                            },
                            default_target=target,
                        )
    except SSRFBlockedError as e:
        logger.warning(f"Blocked unsafe redirect in SQLi test for {target}: {e}")
        return None
    except httpx.RequestError as e:
        logger.warning(f"SQLi test failed for {target}: {e}")
        return None
    except Exception as e:
        logger.error(f"Scanner failed in SQLi test: {str(e)}")
        return {"error": str(e), "status": "failed", "tool": "sqli_scanner"}

    return None


async def run_all_scans(
    target: str,
    scan_id: str = "",
    *,
    allow_active_probes: bool = False,
) -> list[dict]:
    """Run scan checks against a target and return findings.

    Safe passive checks (Security Headers, SSL/TLS, Ports, DNS) always run.
    Active probes (XSS, SQLi) run only when ``allow_active_probes=True``
    (verified asset ownership + explicit caller opt-in).
    """
    import asyncio
    from concurrent.futures import ThreadPoolExecutor

    from app.services.crtsh_client import search_certificates
    from app.services.dns_scanner import scan_dns
    from app.services.intelligence.breach_intel import breach_scan
    from app.services.intelligence.censys_intel import censys_scan
    from app.services.intelligence.darkweb_intel import darkweb_search
    from app.services.intelligence.intelx_intel import intelx_search
    from app.services.intelligence.phishstats_intel import phishstats_scan
    from app.services.intelligence.recon_ng_intel import recon_ng_scan
    from app.services.intelligence.spiderfoot_intel import spiderfoot_scan
    from app.services.intelligence.urlhaus_intel import urlhaus_scan
    from app.services.nvd_client import check_server_cves
    from app.services.observatory_client import analyze_site
    from app.services.port_scanner import scan_ports
    from app.services.shodan_client import lookup_ip
    from app.services.ssl_scanner import scan_ssl
    from app.services.virustotal_client import check_url_reputation

    hostname = target.replace("http://", "").replace("https://", "").split("/")[0]
    loop = asyncio.get_running_loop()

    # Helper to broadcast progress
    async def _progress(
        phase: str, progress: int, findings_so_far: int, status: str = "running"
    ):
        if scan_id:
            try:
                from app.routers.ws_routes import broadcast_scan_progress

                await broadcast_scan_progress(
                    scan_id,
                    {
                        "phase": phase,
                        "status": status,
                        "progress": progress,
                        "total": 16,
                        "findings_count": findings_so_far,
                    },
                )
            except Exception as e:
                logger.warning(f"Failed to broadcast progress: {e}")

    # ── Phase 1: Core Scans ──────────────────────────
    await _progress("headers", 0, 0)

    probe_tasks = [check_security_headers(target)]
    if allow_active_probes:
        probe_tasks.extend([test_xss(target), test_sqli(target)])

    http_results = await asyncio.gather(
        *probe_tasks,
        return_exceptions=True,
    )
    await _progress(
        "xss_sqli" if allow_active_probes else "headers_complete",
        3,
        sum(1 for r in http_results if isinstance(r, dict)),
    )

    # Socket-based scans in bounded thread pool
    ssl_results: list = []
    port_results: list = []
    dns_results: list = []
    with ThreadPoolExecutor(max_workers=3) as executor:
        try:
            ssl_results = await asyncio.wait_for(
                loop.run_in_executor(executor, scan_ssl, hostname), timeout=20.0
            )
        except asyncio.TimeoutError:
            logger.warning(f"SSL scan timed out for {hostname}")
        except Exception as e:
            logger.error(f"Scanner failed (SSL): {str(e)}")
            raise
        await _progress("ssl", 4, 0)

        try:
            port_results = await asyncio.wait_for(
                loop.run_in_executor(executor, scan_ports, hostname), timeout=20.0
            )
        except asyncio.TimeoutError:
            logger.warning(f"Port scan timed out for {hostname}")
        except Exception as e:
            logger.error(f"Scanner failed (Ports): {str(e)}")
            raise
        await _progress("ports", 5, 0)

        try:
            dns_results = await asyncio.wait_for(
                loop.run_in_executor(executor, scan_dns, target), timeout=20.0
            )
        except asyncio.TimeoutError:
            logger.warning(f"DNS scan timed out for {target}")
        except Exception as e:
            logger.error(f"Scanner failed (DNS): {str(e)}")
            raise
        await _progress("dns", 6, 0)

    # Collect Phase 1 with confirmed probe attribution
    collected_at = datetime.now(timezone.utc).isoformat()
    findings: list[dict] = []
    for result in http_results:
        if isinstance(result, dict):
            item = enrich_finding_contract(result, default_target=target)
            item.setdefault("source", "http_scanner")
            item.setdefault("collected_at", collected_at)
            item.setdefault("evidence_type", "confirmed_probe")
            item.setdefault("confidence", "confirmed")
            findings.append(item)
    for source_name, result_list in (
        ("ssl_scanner", ssl_results),
        ("port_scanner", port_results),
        ("dns_scanner", dns_results),
    ):
        if isinstance(result_list, list):
            for entry in result_list:
                if isinstance(entry, dict):
                    item = enrich_finding_contract(entry, default_target=target)
                    item.setdefault("source", source_name)
                    item.setdefault("collected_at", collected_at)
                    item.setdefault("evidence_type", "confirmed_probe")
                    item.setdefault("confidence", "confirmed")
                    findings.append(item)

    await _progress("osint_start", 6, len(findings))

    # ── Phase 2: OSINT Enrichment ────────────────────
    server_header = ""
    try:
        async with create_safe_async_client(
            timeout=5.0, follow_redirects=True
        ) as client:
            resp = await client.head(target)
            server_header = resp.headers.get("server", "")
    except SSRFBlockedError as e:
        logger.warning(f"Blocked unsafe redirect while fetching server header: {e}")
    except Exception as e:
        logger.warning(f"Failed to fetch server header for CVE check: {e}")

    osint_specs = [
        ("shodan_internetdb", lookup_ip(hostname)),
        ("crtsh", search_certificates(hostname)),
        ("mozilla_observatory", analyze_site(hostname)),
        ("virustotal", check_url_reputation(target)),
        ("nvd_cve", check_server_cves(server_header)),
        ("censys", censys_scan(target)),
        ("phishstats", phishstats_scan(hostname)),
        ("breach_intel", breach_scan(hostname, "domain")),
        ("recon_ng", recon_ng_scan(hostname)),
        ("spiderfoot", spiderfoot_scan(hostname)),
        ("urlhaus", urlhaus_scan(target)),
        ("intelx", intelx_search(hostname)),
        ("darkweb", darkweb_search(hostname)),
    ]

    try:
        osint_results = await asyncio.wait_for(
            asyncio.gather(
                *(coro for _, coro in osint_specs),
                return_exceptions=True,
            ),
            timeout=25.0,
        )
    except asyncio.TimeoutError:
        logger.warning(
            f"OSINT enrichment timed out for {target}; returning partial findings"
        )
        osint_results = []

    osint_timestamp = datetime.now(timezone.utc).isoformat()
    succeeded_sources = sum(
        1 for item in osint_results if not isinstance(item, Exception)
    )
    from app.core.observability import record_osint_coverage

    record_osint_coverage(succeeded_sources, len(osint_specs))
    coverage_label = f"{succeeded_sources}/{len(osint_specs)}"

    for (source_name, _), osint_item in zip(osint_specs, osint_results):
        if isinstance(osint_item, Exception):
            logger.error(f"OSINT source '{source_name}' failed: {osint_item}")
        elif isinstance(osint_item, list):
            for entry in osint_item:
                if isinstance(entry, dict):
                    tagged = enrich_finding_contract(entry, default_target=target)
                    tagged.setdefault("source", source_name)
                    tagged.setdefault("collected_at", osint_timestamp)
                    tagged.setdefault("evidence_type", "osint_enrichment")
                    tagged.setdefault("confidence", "inferred")
                    tagged.setdefault("osint_coverage", coverage_label)
                    findings.append(tagged)
        elif isinstance(osint_item, dict):
            if osint_item.get("status") == "success":
                findings.append(
                    enrich_finding_contract(
                        {
                            "type": "Identity Breach Intelligence",
                            "description": f"Target appeared in {osint_item.get('total_breaches', 0)} breaches/leaks.",
                            "severity": "High"
                            if osint_item.get("total_breaches", 0) > 0
                            else "Info",
                            "module": "breach_intel",
                            "source": source_name,
                            "collected_at": osint_timestamp,
                            "evidence_type": "osint_enrichment",
                            "confidence": "inferred",
                            "osint_coverage": coverage_label,
                            "data": osint_item,
                        },
                        default_target=target,
                    )
                )

    await _progress("done", 16, len(findings), status="complete")

    return findings
