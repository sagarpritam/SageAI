"""Generate deterministic, CI-verified release metrics from live codebase state.

Replaces hand-maintained test, route, migration, and build counts across
documentation with a single machine-readable artifact derived from:
- pyproject.toml package version
- Alembic migration heads
- Live FastAPI route inventory via app.core.product_scope
- Optional pytest JUnit XML results (--junit-xml)
- Optional Next.js routes-manifest.json (--frontend-routes-manifest)
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import tomllib
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

try:
    import defusedxml.ElementTree as ET
except ImportError:  # pragma: no cover - stdlib fallback for minimal local envs
    import xml.etree.ElementTree as ET  # nosec B405
from alembic.config import Config
from alembic.script import ScriptDirectory

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from app.services.monitoring.metrics_service import SLO_TARGETS  # noqa: E402


def read_package_version(root: Path = ROOT) -> str:
    pyproject = tomllib.loads((root / "pyproject.toml").read_text(encoding="utf-8"))
    return str(pyproject["project"]["version"])


def read_alembic_heads(root: Path = ROOT) -> list[str]:
    cfg = Config(str(root / "alembic.ini"))
    cfg.set_main_option("script_location", str(root / "alembic"))
    script = ScriptDirectory.from_config(cfg)
    return list(script.get_heads())


def read_git_sha(root: Path = ROOT) -> str | None:
    try:
        proc = subprocess.run(
            ["git", "rev-parse", "--short", "HEAD"],
            cwd=str(root),
            capture_output=True,
            text=True,
            check=True,
        )
        return proc.stdout.strip() or None
    except Exception:
        return os.getenv("GITHUB_SHA", "")[:8] or None


def measure_core_route_scope(root: Path = ROOT) -> dict[str, Any]:
    """Inspect default core-supported FastAPI route surface in a clean subprocess."""
    probe = (
        "import json; "
        "from app.core.config import settings; "
        "from app.core.product_scope import build_scope_summary; "
        "from app.main import app; "
        "print(json.dumps(build_scope_summary("
        "app, experimental_enabled=settings.experimental_routes_enabled, "
        "labs_enabled=settings.labs_enabled)))"
    )
    env = os.environ.copy()
    env.pop("SAGEAI_ENABLE_EXPERIMENTAL", None)
    env.pop("SAGEAI_ENABLE_LABS", None)
    proc = subprocess.run(
        [sys.executable, "-c", probe],
        cwd=str(root),
        capture_output=True,
        text=True,
        env=env,
        check=True,
    )
    return json.loads(proc.stdout.strip().splitlines()[-1])


def parse_junit_xml(junit_path: Path) -> dict[str, Any]:
    """Parse pytest JUnit XML into measured test pass/fail/skip counts."""
    tree = ET.parse(str(junit_path))  # nosec B314 - prefers defusedxml; local CI junit only
    root = tree.getroot()
    suites = [root] if root.tag == "testsuite" else list(root.findall("testsuite"))

    total = 0
    failures = 0
    errors = 0
    skipped = 0
    time_s = 0.0
    for suite in suites:
        total += int(suite.attrib.get("tests", 0))
        failures += int(suite.attrib.get("failures", 0))
        errors += int(suite.attrib.get("errors", 0))
        skipped += int(suite.attrib.get("skipped", 0))
        time_s += float(suite.attrib.get("time", 0.0))

    passed = max(0, total - failures - errors - skipped)
    return {
        "total": total,
        "passed": passed,
        "failures": failures,
        "errors": errors,
        "skipped": skipped,
        "duration_seconds": round(time_s, 2),
        "source": str(junit_path.name),
    }


def parse_frontend_routes_manifest(manifest_path: Path) -> dict[str, Any]:
    """Extract Next.js static + dynamic route counts from routes-manifest.json."""
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    static_routes = len(manifest.get("staticRoutes", []))
    dynamic_routes = len(manifest.get("dynamicRoutes", []))
    data_routes = len(manifest.get("dataRoutes", []))
    return {
        "static_routes": static_routes,
        "dynamic_routes": dynamic_routes,
        "data_routes": data_routes,
        "total_routes": static_routes + dynamic_routes,
        "source": str(manifest_path.name),
    }


def build_release_metrics(
    *,
    root: Path = ROOT,
    junit_xml: Path | None = None,
    frontend_manifest: Path | None = None,
) -> dict[str, Any]:
    """Collect measured release metrics without fabricating unmeasured values."""
    test_results = (
        parse_junit_xml(junit_xml) if junit_xml and junit_xml.exists() else None
    )
    frontend_routes = (
        parse_frontend_routes_manifest(frontend_manifest)
        if frontend_manifest and frontend_manifest.exists()
        else None
    )

    return {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "version": read_package_version(root),
        "git_sha": read_git_sha(root),
        "alembic_heads": read_alembic_heads(root),
        "canonical_deployment": {
            "frontend": "Vercel (root vercel.json -> sage-web Next.js 16)",
            "backend_and_workers": "docker-compose.prod.yml (FastAPI + Celery + PostgreSQL 16 + Redis 7)",
            "default_flags": {
                "SAGEAI_ENABLE_EXPERIMENTAL": False,
                "SAGEAI_ENABLE_LABS": False,
                "SAGEAI_ENABLE_SAGESTRIKE": False,
                "NEXT_PUBLIC_ENABLE_LABS": False,
            },
        },
        "default_core_scope": measure_core_route_scope(root),
        "slo_targets": SLO_TARGETS,
        "backend_tests": test_results,
        "frontend_routes": frontend_routes,
    }


def format_markdown_summary(metrics: dict[str, Any]) -> str:
    scope = metrics["default_core_scope"]
    ops = scope["mounted_operations"]
    lines = [
        f"## SageAI Release Metrics (`v{metrics['version']}`)",
        "",
        f"- **Generated:** `{metrics['generated_at']}`",
        f"- **Git SHA:** `{metrics['git_sha'] or 'unknown'}`",
        f"- **Alembic Head(s):** `{', '.join(metrics['alembic_heads'])}`",
        f"- **Default Runtime Scope:** `{scope['product_scope_mode']}` "
        f"(`{ops['total']}` total ops: `{ops['supported']}` supported, "
        f"`{ops['internal']}` internal, `{ops['deprecated']}` deprecated, "
        f"`{ops['experimental']}` experimental)",
    ]
    tests = metrics.get("backend_tests")
    if tests:
        lines.append(
            f"- **Backend Pytest:** `{tests['passed']}/{tests['total']}` passed "
            f"(`{tests['failures']}` failed, `{tests['errors']}` errors, "
            f"`{tests['skipped']}` skipped in `{tests['duration_seconds']}s`)"
        )
    else:
        lines.append("- **Backend Pytest:** not measured in this invocation")

    fe = metrics.get("frontend_routes")
    if fe:
        lines.append(
            f"- **Next.js App Routes:** `{fe['total_routes']}` "
            f"(`{fe['static_routes']}` static, `{fe['dynamic_routes']}` dynamic)"
        )
    slo_targets = metrics.get("slo_targets") or {}
    if slo_targets:
        lines.append(
            f"- **Defined SLO Objectives:** `{len(slo_targets)}` runtime-measured targets via `GET /metrics/operations`"
        )
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Generate SageAI release metrics JSON."
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("release-metrics.json"),
        help="Path to write JSON metrics output.",
    )
    parser.add_argument(
        "--markdown-output",
        type=Path,
        default=None,
        help="Optional path to write Markdown release summary.",
    )
    parser.add_argument(
        "--junit-xml",
        type=Path,
        default=None,
        help="Optional pytest JUnit XML file path.",
    )
    parser.add_argument(
        "--frontend-routes-manifest",
        type=Path,
        default=None,
        help="Optional Next.js routes-manifest.json path.",
    )
    args = parser.parse_args(argv)

    metrics = build_release_metrics(
        root=ROOT,
        junit_xml=args.junit_xml,
        frontend_manifest=args.frontend_routes_manifest,
    )
    args.output.write_text(json.dumps(metrics, indent=2) + "\n", encoding="utf-8")
    if args.markdown_output is not None:
        args.markdown_output.write_text(
            format_markdown_summary(metrics), encoding="utf-8"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
