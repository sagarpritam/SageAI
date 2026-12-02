import re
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
    seen = set()
    duplicates = []
    for route in app.routes:
        if isinstance(route, APIRoute):
            for method in route.methods or ():
                if method in ("HEAD", "OPTIONS"):
                    continue
                key = (method, route.path)
                if key in seen:
                    duplicates.append(key)
                seen.add(key)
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
        assert res.status_code in (401, 403), f"{method} {path} returned {res.status_code}"
