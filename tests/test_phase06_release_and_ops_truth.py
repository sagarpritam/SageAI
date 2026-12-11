"""Regression tests for CI release metrics generation and consolidated ops truth."""

import json
from pathlib import Path

from scripts.generate_release_metrics import (
    build_release_metrics,
    format_markdown_summary,
    parse_frontend_routes_manifest,
    parse_junit_xml,
)
from scripts.generate_release_metrics import (
    main as generate_metrics_main,
)

ROOT = Path(__file__).resolve().parent.parent


def test_build_release_metrics_reports_measured_facts_without_fabrication():
    metrics = build_release_metrics(root=ROOT)
    assert metrics["version"] == "14.0.0"
    assert len(metrics["alembic_heads"]) >= 1
    assert metrics["backend_tests"] is None
    assert metrics["frontend_routes"] is None

    scope = metrics["default_core_scope"]
    assert scope["product_scope_mode"] == "core-supported"
    assert scope["unclassified_paths"] == []
    assert scope["mounted_operations"]["experimental"] == 0
    assert scope["mounted_operations"]["supported"] > 0

    flags = metrics["canonical_deployment"]["default_flags"]
    assert flags["SAGEAI_ENABLE_EXPERIMENTAL"] is False
    assert flags["SAGEAI_ENABLE_LABS"] is False
    assert flags["SAGEAI_ENABLE_SAGESTRIKE"] is False
    assert flags["NEXT_PUBLIC_ENABLE_LABS"] is False
    assert "scan_queue_delay_p95_ms" in metrics["slo_targets"]
    assert "scan_completion_rate" in metrics["slo_targets"]


def test_parse_junit_xml_and_frontend_manifest_and_cli(tmp_path):
    junit_file = tmp_path / "junit-backend.xml"
    junit_file.write_text(
        """<?xml version="1.0" encoding="utf-8"?>
<testsuites>
  <testsuite name="pytest" tests="10" failures="1" errors="0" skipped="2" time="4.5">
    <testcase classname="a" name="b" />
  </testsuite>
</testsuites>
""",
        encoding="utf-8",
    )
    parsed_junit = parse_junit_xml(junit_file)
    assert parsed_junit["total"] == 10
    assert parsed_junit["passed"] == 7
    assert parsed_junit["failures"] == 1
    assert parsed_junit["errors"] == 0
    assert parsed_junit["skipped"] == 2

    manifest_file = tmp_path / "routes-manifest.json"
    manifest_file.write_text(
        json.dumps(
            {
                "staticRoutes": [{"page": "/"}, {"page": "/login"}],
                "dynamicRoutes": [{"page": "/history/[id]"}],
                "dataRoutes": [],
            }
        ),
        encoding="utf-8",
    )
    parsed_fe = parse_frontend_routes_manifest(manifest_file)
    assert parsed_fe["static_routes"] == 2
    assert parsed_fe["dynamic_routes"] == 1
    assert parsed_fe["total_routes"] == 3

    out_json = tmp_path / "release-metrics.json"
    out_md = tmp_path / "release-metrics.md"
    rc = generate_metrics_main(
        [
            "--output",
            str(out_json),
            "--markdown-output",
            str(out_md),
            "--junit-xml",
            str(junit_file),
            "--frontend-routes-manifest",
            str(manifest_file),
        ]
    )
    assert rc == 0
    written = json.loads(out_json.read_text(encoding="utf-8"))
    assert written["backend_tests"]["passed"] == 7
    assert written["frontend_routes"]["total_routes"] == 3
    md = out_md.read_text(encoding="utf-8")
    assert "7/10" in md
    assert "`3`" in md

    unmeasured_md = format_markdown_summary(build_release_metrics(root=ROOT))
    assert "not measured in this invocation" in unmeasured_md


def test_ci_and_canonical_ops_docs_are_consistent():
    ci_yml = (ROOT / ".github" / "workflows" / "ci.yml").read_text(encoding="utf-8")
    assert "--junitxml=junit-backend.xml" in ci_yml
    assert "scripts/generate_release_metrics.py" in ci_yml
    assert "name: release-metrics" in ci_yml

    deploy_md = (ROOT / "DEPLOY.md").read_text(encoding="utf-8")
    assert "docker-compose.prod.yml" in deploy_md
    assert "598 static/API pages" not in deploy_md
    assert "194 studios" not in deploy_md

    ops_md = (ROOT / "docs" / "DEPLOYMENT_AND_OPERATIONS.md").read_text(
        encoding="utf-8"
    )
    assert "docker-compose.prod.yml" in ops_md
    assert "scripts/generate_release_metrics.py" in ops_md

    reqs = (ROOT / "requirements.txt").read_text(encoding="utf-8")
    assert "Runtime dependencies are declared in ``pyproject.toml``" not in reqs
