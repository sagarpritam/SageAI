"""Live deployment smoke verification for Render, Vercel, and Cloud Run.

Verifies backend health/readiness, public catalog endpoints, fail-closed auth
on protected routes, frontend page rendering, and frontend-to-backend proxy
connectivity.
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from dataclasses import dataclass
from typing import Iterable, Optional

import httpx


@dataclass
class CheckResult:
    name: str
    passed: bool
    status_code: int
    detail: str = ""


def _request_with_retry(
    client: httpx.Client,
    method: str,
    url: str,
    *,
    retries: int = 3,
    retry_delay: float = 2.0,
) -> httpx.Response:
    last_exc: Optional[Exception] = None
    for attempt in range(retries):
        try:
            resp = client.request(method, url)
            if resp.status_code >= 500 and attempt < retries - 1:
                time.sleep(retry_delay)
                continue
            return resp
        except httpx.HTTPError as exc:
            last_exc = exc
            if attempt < retries - 1:
                time.sleep(retry_delay)
    assert last_exc is not None
    raise last_exc


def verify_backend(
    client: httpx.Client,
    backend_url: str,
    *,
    retries: int = 3,
    retry_delay: float = 2.0,
    check_worker: bool = False,
) -> list[CheckResult]:
    """Run live smoke checks against a deployed FastAPI backend."""
    base = backend_url.rstrip("/")
    results: list[CheckResult] = []

    for path in ("/health", "/health/ready"):
        r = _request_with_retry(
            client, "GET", f"{base}{path}", retries=retries, retry_delay=retry_delay
        )
        results.append(
            CheckResult(
                name=f"backend:{path}",
                passed=r.status_code == 200,
                status_code=r.status_code,
                detail=r.text[:160],
            )
        )

    if check_worker:
        w_r = _request_with_retry(
            client,
            "GET",
            f"{base}/health/worker",
            retries=retries,
            retry_delay=retry_delay,
        )
        worker_ok = w_r.status_code == 200
        if worker_ok:
            try:
                worker_ok = w_r.json().get("status") != "degraded"
            except ValueError:
                worker_ok = False
        results.append(
            CheckResult(
                name="backend:/health/worker",
                passed=worker_ok,
                status_code=w_r.status_code,
                detail=w_r.text[:160],
            )
        )

    plans_r = _request_with_retry(
        client, "GET", f"{base}/org/plans", retries=retries, retry_delay=retry_delay
    )
    plans_ok = plans_r.status_code == 200
    if plans_ok:
        try:
            plans_json = plans_r.json()
            plans_ok = isinstance(plans_json, dict) and "free" in plans_json
        except ValueError:
            plans_ok = False
    results.append(
        CheckResult(
            name="backend:/org/plans",
            passed=plans_ok,
            status_code=plans_r.status_code,
            detail="valid plan catalog" if plans_ok else plans_r.text[:160],
        )
    )

    for protected_path in ("/org/plan", "/scans"):
        prot_r = _request_with_retry(
            client,
            "GET",
            f"{base}{protected_path}",
            retries=1,
            retry_delay=0.0,
        )
        results.append(
            CheckResult(
                name=f"backend:auth:{protected_path}",
                passed=prot_r.status_code in (401, 403),
                status_code=prot_r.status_code,
                detail="fail-closed"
                if prot_r.status_code in (401, 403)
                else f"unexpected status {prot_r.status_code}",
            )
        )

    return results


def verify_frontend(
    client: httpx.Client,
    frontend_url: str,
    *,
    require_connected: bool = True,
    retries: int = 3,
    retry_delay: float = 2.0,
) -> list[CheckResult]:
    """Run live smoke checks against a deployed Next.js frontend."""
    base = frontend_url.rstrip("/")
    results: list[CheckResult] = []

    for page_path in ("/", "/login", "/invite"):
        r = _request_with_retry(
            client,
            "GET",
            f"{base}{page_path}",
            retries=retries,
            retry_delay=retry_delay,
        )
        results.append(
            CheckResult(
                name=f"frontend:{page_path}",
                passed=200 <= r.status_code < 400,
                status_code=r.status_code,
            )
        )

    health_r = _request_with_retry(
        client,
        "GET",
        f"{base}/api/health",
        retries=retries,
        retry_delay=retry_delay,
    )
    proxy_ok = health_r.status_code == 200
    detail = health_r.text[:200]
    if proxy_ok:
        try:
            data = health_r.json()
            api_healthy = data.get("api") == "healthy"
            mode_ok = (not require_connected) or (data.get("mode") == "connected")
            proxy_ok = bool(api_healthy and mode_ok)
            detail = json.dumps(data)
        except ValueError:
            proxy_ok = False
    results.append(
        CheckResult(
            name="frontend:/api/health",
            passed=proxy_ok,
            status_code=health_r.status_code,
            detail=detail,
        )
    )

    return results


def main(argv: Optional[Iterable[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Verify live SageAI deployment.")
    parser.add_argument("--backend-url", default="", help="Deployed FastAPI base URL")
    parser.add_argument(
        "--frontend-url", default="", help="Deployed Next.js frontend base URL"
    )
    parser.add_argument(
        "--no-require-connected",
        action="store_true",
        help="Allow /api/health without mode=='connected'",
    )
    parser.add_argument(
        "--check-worker",
        action="store_true",
        help="Also verify GET /health/worker returns 200 healthy",
    )
    parser.add_argument("--timeout", type=float, default=15.0)
    args = parser.parse_args(list(argv) if argv is not None else None)

    if not args.backend_url and not args.frontend_url:
        parser.error("Provide at least one of --backend-url or --frontend-url")

    all_results: list[CheckResult] = []
    with httpx.Client(timeout=args.timeout, follow_redirects=True) as client:
        if args.backend_url:
            all_results.extend(
                verify_backend(client, args.backend_url, check_worker=args.check_worker)
            )
        if args.frontend_url:
            all_results.extend(
                verify_frontend(
                    client,
                    args.frontend_url,
                    require_connected=not args.no_require_connected,
                )
            )

    for res in all_results:
        icon = "PASS" if res.passed else "FAIL"
        suffix = f" ({res.detail})" if res.detail else ""
        print(f"[{icon}] {res.name} -> HTTP {res.status_code}{suffix}")

    return 0 if all(r.passed for r in all_results) else 1


if __name__ == "__main__":
    sys.exit(main())
