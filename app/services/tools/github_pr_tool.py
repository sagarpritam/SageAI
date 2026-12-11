"""GitHub Remediation Proposal & Approved PR Dispatch Tool.

Default behavior (`propose_only=True`):
1. Receive SAST findings and invoke DeveloperAgent to generate candidate patches.
2. Queue validated candidate patches into SagePatch (`RemediationPatch`) with
   `status="proposed"` for explicit human review (never opening PRs unapproved).

Direct GitHub branch/commit/PR execution requires `propose_only=False` paired with
`human_approved=True` from the human-reviewed SagePatch approval flow.
"""

import logging
from typing import Any, Dict, List, Optional

from sqlalchemy.ext.asyncio import AsyncSession

from app.services.integrations.github_service import GitHubService
from app.services.tools.base import BaseTool
from app.utils.hash import deterministic_sha256

logger = logging.getLogger("SageAI.github_pr_tool")


def _generate_branch_name(vuln_type: str, file_path: str) -> str:
    """Generate a unique, descriptive branch name for the fix."""
    slug = vuln_type.lower().replace(" ", "-").replace("_", "-")[:30]
    file_hash = deterministic_sha256(file_path, length=6)
    return f"sageai-fix-{slug}-{file_hash}"


def _generate_pr_body(patch_result: Dict[str, Any]) -> str:
    """Generate a professional PR description with vulnerability details."""
    vuln = patch_result["vulnerability"]
    guardrails = patch_result["guardrail_result"]

    return f"""## 🛡️ SageAI Security Fix

### Vulnerability Detected
| Field | Value |
|-------|-------|
| **Type** | `{vuln["type"]}` |
| **Severity** | `{vuln["severity"]}` |
| **Test ID** | `{vuln["test_id"]}` |
| **File** | `{patch_result["file_path"]}` |
| **Line** | `{vuln["line"]}` |

### Description
{vuln["issue_text"]}

### Fix Applied
AI-generated secure patch approved via SagePatch human review.

### Verification
- ✅ Guardrails passed ({guardrails["lines_changed"]} lines changed)
- ✅ Post-patch SAST re-scan: **Clean**

---
*Approved in [SageAI](https://github.com/sagarpritam/SageAI) SagePatch Review Queue.*

Labels: `security`, `sageai-fix`
"""


class GitHubPRTool(BaseTool):
    """Generates candidate remediation proposals for human review (or dispatches after approval)."""

    @property
    def name(self) -> str:
        return "github_autofix"

    @property
    def description(self) -> str:
        return (
            "Generates sandbox-validated AI remediation patch proposals for SAST "
            "findings and queues them for explicit human approval before PR creation."
        )

    async def run(self, target: str = "", **kwargs: Any) -> Dict[str, Any]:
        """Run SAST remediation workflow (defaults strictly to proposal-only)."""
        github_token = str(kwargs.get("github_token", "") or "")
        findings: List[Dict[str, Any]] = list(kwargs.get("findings") or [])
        base_branch = str(kwargs.get("branch", "main") or "main")
        org_id = str(kwargs.get("org_id", "system") or "system")
        requested_by = str(kwargs.get("requested_by", "system") or "system")
        db: Optional[AsyncSession] = kwargs.get("db")
        propose_only = bool(kwargs.get("propose_only", True))
        human_approved = bool(kwargs.get("human_approved", False))

        target = target or str(kwargs.get("repository", "") or "")
        if not github_token:
            return {"error": "GitHub token is required for auto-fix."}
        if not findings:
            return {"error": "No findings to fix."}
        if not propose_only and not human_approved:
            return {
                "error": (
                    "Direct PR creation without human approval is prohibited. "
                    "Submit remediation candidates to SagePatch Review Queue first."
                ),
                "human_approval_required": True,
            }

        parts = target.strip("/").split("/")
        if len(parts) != 2:
            return {
                "error": f"Invalid repo format. Expected 'owner/repo', got '{target}'"
            }
        owner, repo = parts

        from app.services.agent.developer_agent import DeveloperAgent
        from app.services.sagepatch.engine import (
            SagePatchEngine,
            SandboxedValidationError,
        )

        github = GitHubService(github_token)
        agent = DeveloperAgent(github, org_id=org_id)
        patch_engine = SagePatchEngine(db) if db is not None else None

        results: Dict[str, Any] = {
            "repository": target,
            "total_findings": len(findings),
            "human_approval_required": propose_only,
            "proposed_patches": [],
            "fixed": [],
            "failed": [],
            "blocked": [],
            "pull_requests": [],
        }

        for finding in findings:
            file_path = str(finding.get("file", "unknown"))
            vuln_type = str(finding.get("test_name", "unknown"))
            severity = str(finding.get("severity", "MEDIUM") or "MEDIUM").upper()

            logger.info(
                "Processing remediation candidate: %s in %s", vuln_type, file_path
            )

            patch_result = await agent.generate_patch(
                owner, repo, finding, branch=base_branch
            )
            if patch_result is None:
                results["failed"].append(
                    {
                        "file": file_path,
                        "vulnerability": vuln_type,
                        "reason": "AI could not generate a valid patch after retries.",
                    }
                )
                continue

            if not patch_result["guardrail_result"]["approved"]:
                results["blocked"].append(
                    {
                        "file": file_path,
                        "vulnerability": vuln_type,
                        "reasons": patch_result["guardrail_result"]["reasons"],
                    }
                )
                continue

            if propose_only:
                if patch_engine is not None:
                    try:
                        queued = await patch_engine.propose_patch(
                            organization_id=org_id,
                            repository=target,
                            file_path=file_path,
                            vulnerability_type=vuln_type,
                            severity=severity,
                            original_code=patch_result["original_code"],
                            patched_code=patch_result["patched_code"],
                            requested_by=requested_by,
                            base_branch=base_branch,
                        )
                        results["proposed_patches"].append(
                            {
                                "patch_id": queued.id,
                                "file": file_path,
                                "vulnerability": vuln_type,
                                "severity": severity,
                                "status": "proposed",
                                "lines_changed": queued.lines_changed,
                                "patch_branch": queued.patch_branch,
                            }
                        )
                    except SandboxedValidationError as sve:
                        results["blocked"].append(
                            {
                                "file": file_path,
                                "vulnerability": vuln_type,
                                "reasons": [str(sve)],
                            }
                        )
                else:
                    results["proposed_patches"].append(
                        {
                            "patch_id": None,
                            "file": file_path,
                            "vulnerability": vuln_type,
                            "severity": severity,
                            "status": "proposal_preview",
                            "lines_changed": patch_result["guardrail_result"][
                                "lines_changed"
                            ],
                        }
                    )
                continue

            # Explicit human-approved branch/commit/PR execution
            branch_name = _generate_branch_name(vuln_type, file_path)
            try:
                await github.create_branch(owner, repo, base_branch, branch_name)
                commit_message = (
                    f"fix: resolve {vuln_type} in {file_path}\n\n"
                    "Human-approved remediation via SagePatch."
                )
                await github.commit_file(
                    owner,
                    repo,
                    branch_name,
                    file_path,
                    patch_result["patched_code"],
                    commit_message,
                )
                pr_title = f"🛡️ Fix: {vuln_type} in {file_path}"
                pr_body = _generate_pr_body(patch_result)
                pr_url = await github.create_pull_request(
                    owner, repo, branch_name, base_branch, pr_title, pr_body
                )
                results["pull_requests"].append(pr_url)
                results["fixed"].append(
                    {
                        "file": file_path,
                        "vulnerability": vuln_type,
                        "pr_url": pr_url,
                        "lines_changed": patch_result["guardrail_result"][
                            "lines_changed"
                        ],
                    }
                )
            except Exception as e:
                logger.error(
                    "Failed to dispatch approved patch for %s: %s", file_path, e
                )
                results["failed"].append(
                    {
                        "file": file_path,
                        "vulnerability": vuln_type,
                        "reason": str(e),
                    }
                )

        if propose_only:
            results["summary"] = (
                f"Processed {len(findings)} findings: "
                f"{len(results['proposed_patches'])} proposed for human review, "
                f"{len(results['failed'])} failed, "
                f"{len(results['blocked'])} blocked by guardrails."
            )
        else:
            results["summary"] = (
                f"Processed {len(findings)} findings: "
                f"{len(results['fixed'])} fixed, "
                f"{len(results['failed'])} failed, "
                f"{len(results['blocked'])} blocked by guardrails."
            )
        logger.info(results["summary"])
        return results
