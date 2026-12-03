import json
import os
import re
import subprocess
import sys
import tomllib
from pathlib import Path

from fastapi.routing import APIRoute
from fastapi.testclient import TestClient

from app.core import database
from app.main import app


def test_database_logger_defined():
    assert hasattr(database, "logger")


def test_version_consistency_with_pyproject():
    pyproject = tomllib.loads(Path("pyproject.toml").read_text(encoding="utf-8"))
    expected = pyproject["project"]["version"]
    assert app.version == expected
    client = TestClient(app)
    res = client.get("/health")
    assert res.status_code == 200
    assert res.json()["version"] == expected
    assert re.match(r"^\d+\.\d+\.\d+$", res.json()["version"])


def test_no_duplicate_api_method_paths():
    def _iter_api_routes(routes, prefix=""):
        for route in routes:
            if isinstance(route, APIRoute):
                yield prefix + route.path, route
            elif hasattr(route, "original_router"):
                ctx = getattr(route, "include_context", None)
                ctx_prefix = getattr(ctx, "prefix", "") or ""
                yield from _iter_api_routes(
                    route.original_router.routes, prefix + ctx_prefix
                )
            elif hasattr(route, "routes"):
                yield from _iter_api_routes(route.routes, prefix)

    seen = set()
    duplicates = []
    for full_path, route in _iter_api_routes(app.routes):
        for method in route.methods or ():
            if method in ("HEAD", "OPTIONS"):
                continue
            key = (method, full_path)
            if key in seen:
                duplicates.append(key)
            seen.add(key)
    assert len(seen) > 0
    assert duplicates == [], f"Duplicate routes detected: {duplicates}"


def test_core_routes_enforce_authentication():
    client = TestClient(app)
    protected_probes = [
        ("GET", "/scans"),
        ("POST", "/scan"),
        ("GET", "/autofix/patches"),
        ("POST", "/billing/checkout?plan=pro"),
        ("GET", "/org/users"),
        ("GET", "/org/audit-logs"),
        ("GET", "/api-keys"),
    ]
    for method, path in protected_probes:
        res = client.request(method, path)
        assert res.status_code in (401, 403), (
            f"{method} {path} returned {res.status_code}"
        )


def test_labs_gating_core_and_full_modes():
    from app.core.config import settings

    client = TestClient(app)
    assert client.get("/health").json().get("labs_enabled") is settings.labs_enabled

    probe = (
        "import json; "
        "from fastapi.testclient import TestClient; "
        "from app.main import app; "
        "c = TestClient(app); "
        "print(json.dumps({"
        "'health': c.get('/health').json(), "
        "'scans_status': c.get('/scans').status_code, "
        "'labs_status': c.get('/telecom-5g/slices').status_code"
        "}))"
    )
    for flag, expected_labs, expected_labs_statuses in (
        ("true", True, (401, 403)),
        ("false", False, (404,)),
    ):
        env = os.environ.copy()
        env["SAGEAI_ENABLE_LABS"] = flag
        proc = subprocess.run(
            [sys.executable, "-c", probe],
            capture_output=True,
            text=True,
            env=env,
            check=True,
        )
        data = json.loads(proc.stdout.strip().splitlines()[-1])
        assert data["health"].get("labs_enabled") is expected_labs
        assert data["scans_status"] in (401, 403)
        assert data["labs_status"] in expected_labs_statuses
