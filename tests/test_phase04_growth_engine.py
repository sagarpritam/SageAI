"""Phase 4 Compounding Growth Engine Tests (CLI, PR Annotations, Badges, Plans & Telemetry Moat)."""

import json
import uuid

import pytest

import app.core.database as db_module
from app.models.finding import Finding, FindingSeverity, FindingStatus
from app.models.remediation_patch import RemediationPatch
from app.models.scan import Scan
from app.services.growth.badge_service import compute_security_grade
from app.services.growth.telemetry_flywheel import (
    record_exploit_outcome,
    record_patch_outcome,
)
from app.services.llm.gateway import LLMGateway
from sageai_cli.main import main as cli_main


async def _create_tenant_headers(client, prefix: str):
    uid = uuid.uuid4().hex[:8]
    email = f"{prefix}_{uid}@sageai-phase4.com"
    password = "StrongPassword123!"
    org_name = f"Phase4_{prefix}_{uid}"
    reg = await client.post(
        "/auth/register",
        json={"email": email, "password": password, "organization_name": org_name},
    )
    assert reg.status_code == 201
    login = await client.post(
        "/auth/login", json={"email": email, "password": password}
    )
    assert login.status_code == 200
    token = login.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}
    users = (await client.get("/org/users", headers=headers)).json()
    return headers, org_name, users[0]["id"]


def test_sageai_cli_scan_github_annotations_fix_and_sarif(tmp_path, capsys):
    """Verify sageai CLI produces GitHub annotations, AST fixes, SARIF v2.1.0, and fail exit codes."""
    vuln_file = tmp_path / "app.py"
    vuln_file.write_text(
        "import os\n"
        "def ping(host):\n"
        "    return os.system('ping ' + host)\n"
        "def calc(expr):\n"
        "    return eval(expr)\n",
        encoding="utf-8",
    )
    sarif_out = tmp_path / "out.sarif"

    exit_code = cli_main(
        [
            "scan",
            str(tmp_path),
            "--format",
            "github",
            "--fix",
            "--sarif",
            str(sarif_out),
            "--fail-on-high",
        ]
    )
    assert exit_code == 1
    captured = capsys.readouterr().out
    assert "::error file=" in captured
    assert "SagePatch synthesized" in captured

    assert sarif_out.exists()
    sarif = json.loads(sarif_out.read_text(encoding="utf-8"))
    assert sarif["version"] == "2.1.0"
    assert len(sarif["runs"][0]["results"]) >= 2

    json_exit = cli_main(["scan", str(tmp_path), "--format", "json", "--fix"])
    assert json_exit == 0
    json_out = json.loads(capsys.readouterr().out)
    assert json_out["total_findings"] >= 2
    assert len(json_out["patches"]) >= 1
    assert json_out["patches"][0]["syntax_valid"] is True


@pytest.mark.asyncio
async def test_ci_gate_pr_annotations_and_repo_svg_badge(client):
    """Verify POST /ci/gate emits PR annotations/markdown and powers public repo SVG badge."""
    headers, _, _ = await _create_tenant_headers(client, "ci_badge")
    repo = f"acme/service-{uuid.uuid4().hex[:6]}"

    res = await client.post(
        "/ci/gate",
        headers=headers,
        json={
            "repository": repo,
            "commit_sha": "deadbeef1234567890",
            "branch": "feat/auth",
            "pr_number": 42,
            "trigger_autofix": False,
            "findings": [
                {
                    "file": "app/auth.py",
                    "line": 17,
                    "severity": "HIGH",
                    "type": "Weak JWT Secret",
                    "issue_text": "Static signing secret detected",
                }
            ],
        },
    )
    assert res.status_code == 200
    body = res.json()
    assert body["passed"] is False
    assert body["security_grade"]["grade"] == "B"
    assert len(body["annotations"]) == 1
    assert body["annotations"][0]["path"] == "app/auth.py"
    assert "Generate Verified SagePatch" in body["pr_comment_markdown"]

    # Public repo badge reflects grade B without authentication
    owner, name = repo.split("/")
    badge_res = await client.get(f"/badge/repo/{owner}/{name}.svg")
    assert badge_res.status_code == 200
    assert badge_res.headers["content-type"].startswith("image/svg+xml")
    assert "Grade B" in badge_res.text

    # Unseen repo returns friendly Scan Free shield
    unseen_res = await client.get("/badge/repo/unknown-org/unseen-repo.svg")
    assert unseen_res.status_code == 200
    assert "Scan Free" in unseen_res.text


@pytest.mark.asyncio
async def test_public_shared_scan_svg_badge_and_grade_calc(client):
    """Verify shared scan token serves live SVG grade badge and blocks invalid tokens."""
    grade_ap, score_ap, _ = compute_security_grade(risk_score=0.0)
    assert grade_ap == "A+"
    assert score_ap == 100

    assert (await client.get("/badge/scan/nonexistent-token.svg")).status_code == 404

    headers, _, user_id = await _create_tenant_headers(client, "scan_badge")
    finops = (await client.get("/metrics/finops", headers=headers)).json()
    org_id = finops["organization_id"]
    token = f"share-{uuid.uuid4().hex[:10]}"

    async with db_module.AsyncSessionLocal() as db:
        scan = Scan(
            id=str(uuid.uuid4()),
            target="https://app.example.com",
            organization_id=org_id,
            user_id=user_id,
            status="completed",
            risk_score=10,
            risk_level="Low",
            share_token=token,
        )
        scan.set_findings([{"type": "Missing HSTS", "severity": "medium"}])
        db.add(scan)
        await db.commit()

    svg_res = await client.get(f"/badge/scan/{token}.svg")
    assert svg_res.status_code == 200
    assert svg_res.headers["content-type"].startswith("image/svg+xml")
    assert "Grade A" in svg_res.text


@pytest.mark.asyncio
async def test_four_tier_plans_aligned(client):
    """Verify simplified B2B velocity tiers exist alongside backwards-compatible plans."""
    res = await client.get("/org/plans")
    assert res.status_code == 200
    plans = res.json()
    assert plans["community"]["price_monthly"] == 0
    assert plans["team"]["price_monthly"] == 149
    assert plans["pro"]["price_monthly"] == 499
    assert plans["enterprise"]["price_monthly"] == 2000


@pytest.mark.asyncio
async def test_telemetry_flywheel_captures_triage_and_guides_routing(client):
    """Verify finding triage & SagePatch feedback feed adaptive provider routing."""
    headers, _, user_id = await _create_tenant_headers(client, "flywheel")
    org_id = (await client.get("/metrics/finops", headers=headers)).json()[
        "organization_id"
    ]

    # Unauthenticated access must fail
    assert (await client.get("/growth/flywheel")).status_code in (401, 403)

    # Create a Scan + Finding and triage as confirmed, plus a RemediationPatch
    async with db_module.AsyncSessionLocal() as db:
        scan_id = str(uuid.uuid4())
        finding_id = str(uuid.uuid4())
        patch_id = str(uuid.uuid4())
        scan = Scan(
            id=scan_id,
            target="https://api.example.com",
            organization_id=org_id,
            user_id=user_id,
            status="completed",
        )
        finding = Finding(
            id=finding_id,
            scan_id=scan_id,
            title="SQL Injection in login",
            description="Unsanitized input",
            severity=FindingSeverity.critical,
            status=FindingStatus.new,
        )
        patch = RemediationPatch(
            id=patch_id,
            organization_id=org_id,
            finding_id=finding_id,
            repository="acme/api",
            base_branch="main",
            patch_branch="sagepatch/fix-sqli-1",
            file_path="app/auth.py",
            vulnerability_type="SQL Injection",
            severity="CRITICAL",
            original_code="x = 1",
            patched_code="x = 2",
            diff="-x = 1\n+x = 2",
            lines_changed=2,
            sandbox_passed=True,
            requested_by=user_id,
        )
        db.add_all([scan, finding, patch])
        await db.commit()

    # 1. Confirm finding via API (auto-records ExploitVerificationOutcome)
    triage_res = await client.patch(
        f"/scan/{scan_id}/findings/{finding_id}/status",
        headers=headers,
        json={"status": "confirmed", "notes": "PoC verified"},
    )
    assert triage_res.status_code == 200

    # 2. Record merged_without_edits feedback on SagePatch
    fb_res = await client.post(
        "/growth/flywheel/patch-outcome",
        headers=headers,
        json={
            "patch_id": patch_id,
            "ci_passed": True,
            "merged_without_edits": True,
            "provider": "deepseek",
            "model": "deepseek-r1",
        },
    )
    assert fb_res.status_code == 201
    assert fb_res.json()["patch_status"] == "applied"

    # 3. Seed telemetry showing deepseek with higher precision + clean merge than openai
    async with db_module.AsyncSessionLocal() as db:
        for _ in range(3):
            await record_exploit_outcome(
                db,
                org_id=org_id,
                vulnerability_type="SQL Injection",
                severity="CRITICAL",
                poc_verified=True,
                is_false_positive=False,
                provider="deepseek",
            )
            await record_patch_outcome(
                db,
                org_id=org_id,
                patch_id=patch_id,
                vulnerability_type="SQL Injection",
                sandbox_passed=True,
                ci_passed=True,
                merged_without_edits=True,
                provider="deepseek",
            )
            await record_exploit_outcome(
                db,
                org_id=org_id,
                vulnerability_type="XSS",
                severity="LOW",
                poc_verified=False,
                is_false_positive=True,
                provider="openai",
            )
            await record_patch_outcome(
                db,
                org_id=org_id,
                patch_id=patch_id,
                vulnerability_type="XSS",
                sandbox_passed=False,
                ci_passed=False,
                rejected=True,
                provider="openai",
            )

        selected = await LLMGateway().async_route_task("code_audit", db=db)
        assert selected == "deepseek"

    flywheel_res = await client.get("/growth/flywheel", headers=headers)
    assert flywheel_res.status_code == 200
    fdata = flywheel_res.json()
    assert fdata["tenant"]["exploit_telemetry"]["poc_verified"] >= 4
    assert fdata["tenant"]["patch_telemetry"]["merged_without_edits"] >= 4
    assert fdata["provider_leaderboard"][0]["provider"] == "deepseek"
