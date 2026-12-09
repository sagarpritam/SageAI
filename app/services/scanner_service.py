import logging
from datetime import datetime, timezone

import httpx

from app.core.ssrf import SSRFBlockedError, create_safe_async_client

logger = logging.getLogger("sageai.scanner")


async def check_security_headers(target: str) -> dict | None:
    """Check for missing security headers on the target URL."""
    try:
        async with create_safe_async_client(
            timeout=10.0, follow_redirects=True
        ) as client:
            response = await client.get(target)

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
            return {
                "type": "Missing Security Headers",
                "description": f"The target is missing {len(missing)} recommended security headers.",
                "severity": "Medium",
                "missing_headers": missing,
            }
        return None
    except SSRFBlockedError as e:
        logger.warning(f"Blocked unsafe redirect in security header check: {e}")
        return None
    except httpx.RequestError:
        return None


async def test_xss(target: str) -> dict | None:
    """Test for reflected XSS vulnerability."""
    payloads = [
        "<script>alert('xss')</script>",
        '"><img src=x onerror=prompt(1)>',
        "'-prompt(8)-'",
    ]

    import logging

    logger = logging.getLogger("sageai.scanner")

    try:
        async with create_safe_async_client(
            timeout=10.0, follow_redirects=True, verify=True
        ) as client:
            for payload in payloads:
                test_url = f"{target}{'&' if '?' in target else '?'}q={payload}"
                response = await client.get(test_url)

                if payload in response.text:
                    return {
                        "type": "Reflected XSS",
                        "description": "The target reflects unsanitized script input back into the page.",
                        "severity": "High",
                    }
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


async def test_sqli(target: str) -> dict | None:
    """Test for basic SQL injection indicators."""
    payloads = [
        "' OR '1'='1",
        "1' ORDER BY 1--+",
        "1' UNION SELECT NULL--",
        "1; WAITFOR DELAY '0:0:5'",
    ]

    error_indicators = [
        "sql syntax",
        "mysql",
        "sqlite",
        "postgresql",
        "ora-",
        "warning",
        "unclosed quotation",
        "unterminated string",
        "syntax error",
    ]

    import logging

    logger = logging.getLogger("sageai.scanner")

    try:
        async with create_safe_async_client(
            timeout=10.0, follow_redirects=True, verify=True
        ) as client:
            for payload in payloads:
                test_url = f"{target}{'&' if '?' in target else '?'}id={payload}"
                response = await client.get(test_url)

                body_lower = response.text.lower()
                if any(indicator in body_lower for indicator in error_indicators):
                    return {
                        "type": "SQL Injection",
                        "description": "The target shows database error messages when injected with SQL payloads.",
                        "severity": "Critical",
                    }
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
            item = dict(result)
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
                    item = dict(entry)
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
    coverage_label = f"{succeeded_sources}/{len(osint_specs)}"

    for (source_name, _), osint_item in zip(osint_specs, osint_results):
        if isinstance(osint_item, Exception):
            logger.error(f"OSINT source '{source_name}' failed: {osint_item}")
        elif isinstance(osint_item, list):
            for entry in osint_item:
                if isinstance(entry, dict):
                    tagged = dict(entry)
                    tagged.setdefault("source", source_name)
                    tagged.setdefault("collected_at", osint_timestamp)
                    tagged.setdefault("evidence_type", "osint_enrichment")
                    tagged.setdefault("confidence", "inferred")
                    tagged.setdefault("osint_coverage", coverage_label)
                    findings.append(tagged)
        elif isinstance(osint_item, dict):
            if osint_item.get("status") == "success":
                findings.append(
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
                    }
                )

    await _progress("done", 16, len(findings), status="complete")

    return findings
