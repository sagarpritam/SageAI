"""DevSecOps CI/CD Security Quality Gate & Closed-Loop Remediation Service.

Orchestrates:
1. Parallel execution of SAST and Secret scanners
2. Policy evaluation against organization-defined thresholds
3. Automated closed-loop remediation via SagePatch (opening fix PRs)
4. Multi-channel alerting to SecOps / developer channels
5. Immutable audit logging
"""

import asyncio
import logging
import os
import shutil
import subprocess
import tempfile
from typing import Any, Dict, List, Optional

from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import settings
from app.models.growth import RepoSecurityGrade
from app.models.organization import Organization
from app.services.alerting.dispatcher import dispatch_security_alert
from app.services.audit_service import log_audit_event
from app.services.growth.badge_service import compute_security_grade
from app.services.tools.github_pr_tool import GitHubPRTool
from app.services.tools.sast_scanner import SASTScanner
from app.services.tools.secret_scanner import SecretScanner
from app.utils.helpers import utc_now

logger = logging.getLogger("SageAI.ci_gate")


def evaluate_gate_policy(
    findings: List[Dict[str, Any]], org: Organization
) -> Dict[str, Any]:
    """Evaluate findings against organization CI policy thresholds."""
    counts = {"critical": 0, "high": 0, "medium": 0, "low": 0, "info": 0}
    violations: List[Dict[str, Any]] = []

    fail_on_critical = getattr(org, "ci_fail_on_critical", True)
    fail_on_high = getattr(org, "ci_fail_on_high", True)

    for f in findings:
        sev = str(f.get("severity", "LOW")).lower()
        if sev in counts:
            counts[sev] += 1
        else:
            counts["low"] += 1

        is_violation = False
        if sev == "critical" and fail_on_critical or sev == "high" and fail_on_high:
            is_violation = True

        if is_violation:
            violations.append(f)

    passed = len(violations) == 0

    return {
        "passed": passed,
        "policy": {
            "fail_on_critical": fail_on_critical,
            "fail_on_high": fail_on_high,
        },
        "counts": counts,
        "total_findings": len(findings),
        "total_violations": len(violations),
        "violations": violations,
    }


def build_pr_annotations(findings: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Build GitHub Check Run / PR diff annotations from CI findings."""
    annotations: List[Dict[str, Any]] = []
    for f in findings[:50]:
        sev = str(f.get("severity", "LOW")).upper()
        level = (
            "failure"
            if sev in ("CRITICAL", "HIGH")
            else ("warning" if sev == "MEDIUM" else "notice")
        )
        line_no = max(int(f.get("line") or 1), 1)
        annotations.append(
            {
                "path": str(f.get("file") or "repository"),
                "start_line": line_no,
                "end_line": line_no,
                "annotation_level": level,
                "title": f"[{sev}] {f.get('type', 'Security Finding')}",
                "message": str(
                    f.get("issue_text")
                    or f.get("description")
                    or f.get("type", "Vulnerability detected")
                ),
            }
        )
    return annotations


def build_pr_comment_markdown(
    repository: str,
    commit_sha: str,
    grade: str,
    score: int,
    evaluation: Dict[str, Any],
    remediation_result: Optional[Dict[str, Any]] = None,
) -> str:
    """Format crisp Pull Request annotation comment with 1-click SagePatch trigger link."""
    counts = evaluation["counts"]
    status_label = "PASSED" if evaluation["passed"] else "ACTION REQUIRED"
    frontend = settings.FRONTEND_URL.rstrip("/")
    badge_url = f"{frontend}/api/badge/repo/{repository}"
    patch_cta = (
        f"{frontend}/dashboard?tab=autofix&repo={repository}&sha={commit_sha[:12]}"
    )

    lines = [
        f"## SageAI Security Gate — Grade **{grade}** ({score}/100) · `{status_label}`",
        "",
        f"[![SageAI Verified Grade {grade}]({badge_url})]({patch_cta})",
        "",
        "| Critical | High | Medium | Low | Total Violations |",
        "| :---: | :---: | :---: | :---: | :---: |",
        f"| {counts['critical']} | {counts['high']} | {counts['medium']} | {counts['low']} | {evaluation['total_violations']} |",
        "",
    ]
    if remediation_result and remediation_result.get("proposed_patches"):
        lines.append(
            f"- **SagePatch Proposals Queued:** {len(remediation_result['proposed_patches'])} "
            "candidate patch(es) awaiting human approval in the Review Queue"
        )
    elif remediation_result and remediation_result.get("pull_requests"):
        pr_links = ", ".join(
            pr.get("url", "") if isinstance(pr, dict) else str(pr)
            for pr in remediation_result["pull_requests"]
            if (pr.get("url") if isinstance(pr, dict) else pr)
        )
        lines.append(f"- **SagePatch Approved PRs:** {pr_links}")
    lines.append(
        f"- **1-Click Action:** [Generate Verified SagePatch Fixes]({patch_cta})"
    )
    return "\n".join(lines)


async def run_parallel_security_matrix(
    repo_target: str,
    github_token: str = "",
    branch: str = "main",
) -> List[Dict[str, Any]]:
    """Clone repository once and execute SAST and Secret scanners in parallel."""
    owner_repo = repo_target.strip("/")
    if not owner_repo or owner_repo.startswith("-") or branch.startswith("-"):
        logger.warning("Rejected invalid repository or branch for CI matrix scan.")
        return []
    tmp_dir = tempfile.mkdtemp(prefix="sageai_ci_matrix_")

    try:
        if github_token:
            clone_url = (
                f"https://x-access-token:{github_token}@github.com/{owner_repo}.git"
            )
        else:
            clone_url = f"https://github.com/{owner_repo}.git"

        # Clone repo off the event loop (non-interactive, option-injection safe)
        git_env = {**os.environ, "GIT_TERMINAL_PROMPT": "0"}
        proc = await asyncio.to_thread(
            subprocess.run,
            [
                "git",
                "clone",
                "--depth",
                "1",
                "--branch",
                branch,
                "--",
                clone_url,
                tmp_dir,
            ],
            capture_output=True,
            text=True,
            timeout=60,
            env=git_env,
        )
        if proc.returncode != 0:
            stderr_safe = (
                proc.stderr.replace(github_token, "***")
                if github_token and proc.stderr
                else proc.stderr
            )
            logger.warning(f"Failed to clone {owner_repo}: {stderr_safe}")
            return []

        # Run scanners concurrently via asyncio.gather
        sast = SASTScanner()
        secret = SecretScanner()

        # Both tools run in parallel against the cloned workspace
        sast_coro = sast._run_bandit(tmp_dir, owner_repo)
        secret_coro = secret.run(tmp_dir)

        sast_res, secret_res = await asyncio.gather(
            sast_coro, secret_coro, return_exceptions=True
        )

        combined_findings: List[Dict[str, Any]] = []

        if isinstance(sast_res, list):
            combined_findings.extend(sast_res)
        elif isinstance(sast_res, Exception):
            logger.error(f"SAST task failed during matrix: {sast_res}")

        if isinstance(secret_res, dict) and "findings" in secret_res:
            combined_findings.extend(secret_res["findings"])
        elif isinstance(secret_res, Exception):
            logger.error(f"Secret scan task failed during matrix: {secret_res}")

        return combined_findings

    finally:
        shutil.rmtree(tmp_dir, ignore_errors=True)


async def execute_ci_gate_loop(
    db: AsyncSession,
    org: Organization,
    repository: str,
    commit_sha: str,
    branch: str = "main",
    pr_number: Optional[int] = None,
    provided_findings: Optional[List[Dict[str, Any]]] = None,
    trigger_autofix: bool = True,
    user_id: Optional[str] = None,
    client_ip: Optional[str] = None,
) -> Dict[str, Any]:
    """Execute complete DevSecOps closed loop.

    1. Gathers or parallel-scans security findings.
    2. Evaluates against organizational gate policy.
    3. If failed and enabled, triggers SagePatch closed-loop remediation PR.
    4. Dispatches multi-channel alerts and records audit logs.
    """
    from app.core.encryption import decrypt

    github_token = ""
    if org.github_token_encrypted:
        github_token = decrypt(org.github_token_encrypted) or ""

    # 1. Findings collection: use provided or run parallel matrix
    if provided_findings is not None:
        findings = provided_findings
    else:
        findings = await run_parallel_security_matrix(
            repo_target=repository,
            github_token=github_token,
            branch=branch,
        )

    # 2. Gate evaluation & deterministic security grade
    evaluation = evaluate_gate_policy(findings, org)
    passed = evaluation["passed"]
    counts = evaluation["counts"]
    grade, safety_score, _ = compute_security_grade(
        critical_count=counts["critical"],
        high_count=counts["high"],
        medium_count=counts["medium"],
    )
    annotations = build_pr_annotations(findings)

    # Persist cached repo grade for embeddable SVG badges
    existing_grade = await db.get(RepoSecurityGrade, repository)
    if existing_grade is None:
        db.add(
            RepoSecurityGrade(
                repository=repository,
                organization_id=org.id,
                grade=grade,
                score=safety_score,
                findings_count=len(findings),
                commit_sha=commit_sha,
                updated_at=utc_now(),
            )
        )
    else:
        existing_grade.organization_id = org.id
        existing_grade.grade = grade
        existing_grade.score = safety_score
        existing_grade.findings_count = len(findings)
        existing_grade.commit_sha = commit_sha
        existing_grade.updated_at = utc_now()
    await db.flush()

    remediation_result: Optional[Dict[str, Any]] = None

    # 3. Closed-loop remediation via SagePatch
    should_autofix = (
        not passed
        and trigger_autofix
        and getattr(org, "ci_auto_remediate", False)
        and bool(github_token)
    )

    if should_autofix and evaluation["violations"]:
        logger.info(
            f"CI Gate failed for {repository}@{commit_sha}. Queuing SagePatch proposals..."
        )
        pr_tool = GitHubPRTool()
        try:
            remediation_result = await pr_tool.run(
                target=repository,
                github_token=github_token,
                findings=evaluation["violations"][:5],
                branch=branch,
                org_id=org.id,
                db=db,
                requested_by=f"ci-gate:{commit_sha[:8]}",
                propose_only=True,
            )
        except Exception as e:
            logger.error(f"SagePatch proposal generation error: {e}")
            remediation_result = {"error": str(e)}

    # 4. Multi-channel Alerting
    try:
        status_text = "PASSED ✅" if passed else "FAILED ❌"
        title = f"CI Security Gate {status_text}: {repository} ({branch})"
        details = (
            f"Commit: {commit_sha[:8]} | PR: #{pr_number or 'N/A'}\n"
            f"Findings: {evaluation['counts']['critical']} Critical, "
            f"{evaluation['counts']['high']} High, {evaluation['counts']['medium']} Medium."
        )
        if remediation_result and remediation_result.get("proposed_patches"):
            details += (
                f"\n🛠️ SagePatch queued {len(remediation_result['proposed_patches'])} "
                "remediation proposal(s) awaiting human approval."
            )
        elif remediation_result and remediation_result.get("pull_requests"):
            fix_urls = [
                pr["url"] if isinstance(pr, dict) else str(pr)
                for pr in remediation_result["pull_requests"]
            ]
            details += f"\n🛠️ SagePatch opened remediation PR: {', '.join(fix_urls)}"

        await dispatch_security_alert(
            db=db,
            organization_id=org.id,
            title=title,
            target=f"https://github.com/{repository}/commit/{commit_sha}",
            severity="critical"
            if evaluation["counts"]["critical"] > 0
            else "high"
            if not passed
            else "info",
            risk_score=90.0 if not passed else 10.0,
            details=details,
            findings_count=len(findings),
            metadata={
                "commit_sha": commit_sha,
                "repository": repository,
                "passed": passed,
                "violations_count": len(evaluation["violations"]),
            },
        )
    except Exception as alert_err:
        logger.warning(f"Failed to dispatch CI alert: {alert_err}")

    # 5. Audit Logging
    await log_audit_event(
        db=db,
        organization_id=org.id,
        user_id=user_id,
        action="CI_GATE_EVALUATED",
        resource_type="ci_gate",
        resource_id=commit_sha[:16],
        details={
            "repository": repository,
            "branch": branch,
            "commit_sha": commit_sha,
            "pr_number": pr_number,
            "passed": passed,
            "violations": len(evaluation["violations"]),
            "autofix_triggered": should_autofix,
        },
        ip_address=client_ip,
    )

    pr_comment_markdown = build_pr_comment_markdown(
        repository=repository,
        commit_sha=commit_sha,
        grade=grade,
        score=safety_score,
        evaluation=evaluation,
        remediation_result=remediation_result,
    )

    return {
        "status": "passed" if passed else "failed",
        "passed": passed,
        "repository": repository,
        "branch": branch,
        "commit_sha": commit_sha,
        "pr_number": pr_number,
        "security_grade": {"grade": grade, "score": safety_score},
        "annotations": annotations,
        "pr_comment_markdown": pr_comment_markdown,
        "evaluation": evaluation,
        "remediation": remediation_result,
        "recommendation": (
            "All security checks passed. Approved for merge."
            if passed
            else "Security gate thresholds exceeded. Review blocking findings or merge SagePatch remediation PR."
        ),
    }
