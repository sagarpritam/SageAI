"""Unit tests for scripts/verify_live_deploy.py."""

import json

import httpx

from scripts.verify_live_deploy import verify_backend, verify_frontend


def test_verify_backend_success_and_fail_closed_auth():
    def handler(request: httpx.Request) -> httpx.Response:
        path = request.url.path
        if path in ("/health", "/health/ready"):
            return httpx.Response(200, json={"status": "ok"})
        if path == "/org/plans":
            return httpx.Response(200, json={"free": {}, "pro": {}})
        if path in ("/org/plan", "/scans"):
            return httpx.Response(401, json={"detail": "Not authenticated"})
        return httpx.Response(404)

    with httpx.Client(transport=httpx.MockTransport(handler)) as client:
        results = verify_backend(
            client, "https://api.example.com", retries=1, retry_delay=0.0
        )

    assert len(results) == 5
    assert all(r.passed for r in results)


def test_verify_backend_flags_unauthenticated_leak():
    def handler(request: httpx.Request) -> httpx.Response:
        if request.url.path == "/org/plan":
            return httpx.Response(200, json={"plan": "free"})
        if request.url.path == "/org/plans":
            return httpx.Response(200, json={"free": {}})
        if request.url.path == "/scans":
            return httpx.Response(401)
        return httpx.Response(200, json={"status": "ok"})

    with httpx.Client(transport=httpx.MockTransport(handler)) as client:
        results = verify_backend(
            client, "https://api.example.com", retries=1, retry_delay=0.0
        )

    by_name = {r.name: r for r in results}
    assert by_name["backend:auth:/org/plan"].passed is False
    assert by_name["backend:auth:/scans"].passed is True


def test_verify_frontend_connected_and_degraded_modes():
    def connected_handler(request: httpx.Request) -> httpx.Response:
        if request.url.path == "/api/health":
            return httpx.Response(
                200,
                content=json.dumps({"api": "healthy", "mode": "connected"}),
                headers={"Content-Type": "application/json"},
            )
        return httpx.Response(200, text="<html>ok</html>")

    def degraded_handler(request: httpx.Request) -> httpx.Response:
        if request.url.path == "/api/health":
            return httpx.Response(
                200,
                content=json.dumps({"api": "healthy", "mode": "standalone"}),
                headers={"Content-Type": "application/json"},
            )
        return httpx.Response(200, text="<html>ok</html>")

    with httpx.Client(transport=httpx.MockTransport(connected_handler)) as client:
        ok_res = verify_frontend(
            client,
            "https://web.example.com",
            require_connected=True,
            retries=1,
            retry_delay=0.0,
        )
    assert all(r.passed for r in ok_res)

    with httpx.Client(transport=httpx.MockTransport(degraded_handler)) as client:
        deg_res = verify_frontend(
            client,
            "https://web.example.com",
            require_connected=True,
            retries=1,
            retry_delay=0.0,
        )
    by_name = {r.name: r for r in deg_res}
    assert by_name["frontend:/api/health"].passed is False


def test_verify_backend_check_worker_healthy_and_degraded():
    def healthy_handler(request: httpx.Request) -> httpx.Response:
        if request.url.path == "/health/worker":
            return httpx.Response(
                200, json={"status": "healthy", "dlq_pending_count": 0}
            )
        if request.url.path in ("/health", "/health/ready"):
            return httpx.Response(200, json={"status": "healthy"})
        if request.url.path == "/org/plans":
            return httpx.Response(200, json={"free": {}})
        return httpx.Response(401)

    with httpx.Client(transport=httpx.MockTransport(healthy_handler)) as client:
        res = verify_backend(
            client,
            "https://api.example.com",
            retries=1,
            retry_delay=0.0,
            check_worker=True,
        )
    by_name = {r.name: r for r in res}
    assert by_name["backend:/health/worker"].passed is True

    def degraded_handler(request: httpx.Request) -> httpx.Response:
        if request.url.path == "/health/worker":
            return httpx.Response(503, json={"status": "degraded"})
        return healthy_handler(request)

    with httpx.Client(transport=httpx.MockTransport(degraded_handler)) as client:
        bad_res = verify_backend(
            client,
            "https://api.example.com",
            retries=1,
            retry_delay=0.0,
            check_worker=True,
        )
    bad_by_name = {r.name: r for r in bad_res}
    assert bad_by_name["backend:/health/worker"].passed is False
    assert bad_by_name["backend:/health/worker"].status_code == 503
