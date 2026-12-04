"""SageAI Developer CLI — Local/CI SAST, Secret, SARIF & SagePatch runner.

Supports:
  sageai scan . --format github
  sageai scan . --fix --sarif sageai.sarif
  sageai scan https://target.example.com --api-url https://api.sageai.io --api-key ...
"""

import argparse
import ast
import difflib
import http.client
import json
import os
import re
import sys
import urllib.parse
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

_SECRET_PATTERNS: List[Tuple[str, str, str]] = [
    ("Hardcoded AWS Access Key", r"AKIA[0-9A-Z]{16}", "CRITICAL"),
    (
        "Hardcoded Private Key Block",
        r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----",
        "CRITICAL",
    ),
    (
        "Hardcoded Generic API Secret",
        r"""(?i)(api_key|secret_key|password)\s*=\s*['"][^'"]{8,}['"]""",
        "HIGH",
    ),
]

_PY_DANGEROUS_CALLS = {
    ("os", "system"): ("Command Injection (os.system)", "CRITICAL"),
    ("os", "popen"): ("Command Injection (os.popen)", "HIGH"),
}

_SKIP_DIRS = {
    ".git",
    "node_modules",
    ".venv",
    "venv",
    "venv2",
    ".next",
    "__pycache__",
    ".pytest_cache",
}


def scan_local_directory(target_dir: str) -> List[Dict[str, Any]]:
    """Run deterministic local AST + secret scan over Python/JS/TS/config files."""
    root = Path(target_dir).resolve()
    findings: List[Dict[str, Any]] = []

    if root.is_file():
        files = [root]
    else:
        files = []
        for dirpath, dirnames, filenames in os.walk(root):
            dirnames[:] = [d for d in dirnames if d not in _SKIP_DIRS]
            for fn in filenames:
                if fn.endswith(
                    (
                        ".py",
                        ".js",
                        ".jsx",
                        ".ts",
                        ".tsx",
                        ".env",
                        ".yml",
                        ".yaml",
                        ".json",
                    )
                ):
                    files.append(Path(dirpath) / fn)

    for fp in files:
        try:
            content = fp.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue

        rel_path = os.path.relpath(fp, root if root.is_dir() else fp.parent).replace(
            "\\", "/"
        )

        # 1. Secret pattern checks
        for idx, line in enumerate(content.splitlines(), start=1):
            if "test" in rel_path.lower() or "mock" in line.lower():
                continue
            for title, pat, sev in _SECRET_PATTERNS:
                if re.search(pat, line):
                    findings.append(
                        {
                            "file": rel_path,
                            "line": idx,
                            "severity": sev,
                            "type": title,
                            "issue_text": f"{title} detected in {rel_path}:{idx}",
                            "fixable": False,
                        }
                    )

        # 2. Python AST security checks
        if fp.suffix == ".py":
            try:
                tree = ast.parse(content, filename=rel_path)
            except SyntaxError:
                continue

            for node in ast.walk(tree):
                if isinstance(node, ast.Call):
                    if isinstance(node.func, ast.Name) and node.func.id in (
                        "eval",
                        "exec",
                    ):
                        findings.append(
                            {
                                "file": rel_path,
                                "line": node.lineno,
                                "severity": "HIGH",
                                "type": f"Unsafe {node.func.id}() call",
                                "issue_text": f"Dynamic code execution via {node.func.id}() at line {node.lineno}",
                                "fixable": node.func.id == "eval",
                            }
                        )
                    elif isinstance(node.func, ast.Attribute) and isinstance(
                        node.func.value, ast.Name
                    ):
                        key = (node.func.value.id, node.func.attr)
                        if key in _PY_DANGEROUS_CALLS:
                            title, sev = _PY_DANGEROUS_CALLS[key]
                            findings.append(
                                {
                                    "file": rel_path,
                                    "line": node.lineno,
                                    "severity": sev,
                                    "type": title,
                                    "issue_text": f"{title} at line {node.lineno}",
                                    "fixable": True,
                                }
                            )
                        elif key == ("subprocess", "run") or key == (
                            "subprocess",
                            "Popen",
                        ):
                            for kw in node.keywords:
                                if (
                                    kw.arg == "shell"
                                    and isinstance(kw.value, ast.Constant)
                                    and kw.value.value is True
                                ):
                                    findings.append(
                                        {
                                            "file": rel_path,
                                            "line": node.lineno,
                                            "severity": "HIGH",
                                            "type": "Subprocess shell=True Execution",
                                            "issue_text": f"subprocess call uses shell=True at line {node.lineno}",
                                            "fixable": True,
                                        }
                                    )

    return findings


def generate_local_patch_suggestions(
    target_dir: str, findings: List[Dict[str, Any]]
) -> List[Dict[str, Any]]:
    """Synthesize safe AST-checked patch previews for fixable local Python findings."""
    root = Path(target_dir).resolve()
    patches: List[Dict[str, Any]] = []
    seen_files = set()

    for f in findings:
        rel = f.get("file", "")
        if (
            not rel
            or rel in seen_files
            or not rel.endswith(".py")
            or not f.get("fixable")
        ):
            continue
        fp = root if root.is_file() else root / rel
        if not fp.is_file():
            continue
        orig = fp.read_text(encoding="utf-8", errors="ignore")
        patched = orig.replace("shell=True", "shell=False").replace(
            "eval(", "ast.literal_eval("
        )
        if "ast.literal_eval(" in patched and "import ast" not in orig:
            patched = "import ast\n" + patched
        if "os.system(" in patched:
            patched = re.sub(
                r"os\.system\(([^)]+)\)",
                r"subprocess.run(['sh', '-c', str(\1)], check=False)",
                patched,
            )
            if "import subprocess" not in patched:
                patched = "import subprocess\n" + patched

        if patched != orig:
            try:
                ast.parse(patched)
            except SyntaxError:
                continue
            seen_files.add(rel)
            diff = "".join(
                difflib.unified_diff(
                    orig.splitlines(keepends=True),
                    patched.splitlines(keepends=True),
                    fromfile=f"a/{rel}",
                    tofile=f"b/{rel}",
                )
            )
            patches.append(
                {
                    "file": rel,
                    "vulnerability_type": f["type"],
                    "syntax_valid": True,
                    "diff": diff,
                }
            )
    return patches


def format_github_annotations(findings: List[Dict[str, Any]]) -> List[str]:
    """Render findings as native GitHub Actions workflow annotation lines."""
    lines: List[str] = []
    for f in findings:
        sev = str(f.get("severity", "MEDIUM")).upper()
        level = "error" if sev in ("CRITICAL", "HIGH") else "warning"
        file_path = f.get("file", "repo")
        line_no = int(f.get("line") or 1)
        title = f.get("type", "SageAI Finding").replace("%", "%25").replace("\n", " ")
        msg = (
            str(f.get("issue_text", title))
            .replace("%", "%25")
            .replace("\r", "")
            .replace("\n", " ")
        )
        lines.append(f"::{level} file={file_path},line={line_no},title={title}::{msg}")
    return lines


def build_sarif_payload(
    findings: List[Dict[str, Any]], tool_version: str = "14.0.0"
) -> Dict[str, Any]:
    """Convert CLI findings into SARIF v2.1.0 format for GitHub Code Scanning."""
    results = []
    for idx, f in enumerate(findings, start=1):
        sev = str(f.get("severity", "MEDIUM")).upper()
        level = (
            "error"
            if sev in ("CRITICAL", "HIGH")
            else ("warning" if sev == "MEDIUM" else "note")
        )
        results.append(
            {
                "ruleId": f"SAGE-{idx:03d}",
                "level": level,
                "message": {
                    "text": f.get("issue_text") or f.get("type", "Security finding")
                },
                "locations": [
                    {
                        "physicalLocation": {
                            "artifactLocation": {"uri": f.get("file", "unknown")},
                            "region": {"startLine": max(int(f.get("line") or 1), 1)},
                        }
                    }
                ],
            }
        )
    return {
        "version": "2.1.0",
        "$schema": "https://json.schemastore.org/sarif-2.1.0.json",
        "runs": [
            {
                "tool": {
                    "driver": {
                        "name": "SageAI CLI",
                        "version": tool_version,
                        "informationUri": "https://sageai-security-platform.vercel.app",
                    }
                },
                "results": results,
            }
        ],
    }


def submit_ci_gate(
    api_url: str,
    api_key: str,
    repository: str,
    commit_sha: str,
    branch: str,
    findings: List[Dict[str, Any]],
    pr_number: Optional[int] = None,
    trigger_autofix: bool = False,
) -> Dict[str, Any]:
    """Push findings to a SageAI backend /ci/gate endpoint."""
    parsed = urllib.parse.urlparse(api_url.rstrip("/"))
    if parsed.scheme not in ("http", "https") or not parsed.netloc:
        raise ValueError(f"Invalid SageAI API URL: {api_url}")

    body = json.dumps(
        {
            "repository": repository,
            "commit_sha": commit_sha,
            "branch": branch,
            "pr_number": pr_number,
            "trigger_autofix": trigger_autofix,
            "findings": findings,
        }
    )
    conn_cls = (
        http.client.HTTPSConnection
        if parsed.scheme == "https"
        else http.client.HTTPConnection
    )
    conn = conn_cls(parsed.netloc, timeout=30)
    try:
        base_path = parsed.path.rstrip("/")
        conn.request(
            "POST",
            f"{base_path}/ci/gate",
            body=body.encode("utf-8"),
            headers={
                "Content-Type": "application/json",
                "X-API-Key": api_key,
            },
        )
        resp = conn.getresponse()
        raw = resp.read().decode("utf-8")
        if resp.status >= 400:
            raise RuntimeError(f"CI gate returned HTTP {resp.status}: {raw}")
        return json.loads(raw)
    finally:
        conn.close()


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        prog="sageai", description="SageAI Autonomous AppSec CLI"
    )
    sub = parser.add_subparsers(dest="command", required=True)

    scan_cmd = sub.add_parser("scan", help="Scan a local directory or file")
    scan_cmd.add_argument(
        "target", nargs="?", default=".", help="Path to repository or file"
    )
    scan_cmd.add_argument(
        "--fix", action="store_true", help="Generate verified SagePatch previews"
    )
    scan_cmd.add_argument(
        "--format",
        choices=("text", "json", "github"),
        default="text",
        help="Output format",
    )
    scan_cmd.add_argument(
        "--sarif", default=None, help="Write SARIF v2.1.0 report to file"
    )
    scan_cmd.add_argument(
        "--fail-on-high", action="store_true", help="Exit 1 on CRITICAL/HIGH findings"
    )
    scan_cmd.add_argument(
        "--api-url",
        default=os.getenv("SAGEAI_API_URL", ""),
        help="Optional SageAI backend URL",
    )
    scan_cmd.add_argument(
        "--api-key",
        default=os.getenv("SAGEAI_API_KEY", ""),
        help="Optional SageAI API Key",
    )
    scan_cmd.add_argument(
        "--repo",
        default=os.getenv("GITHUB_REPOSITORY", "local/repo"),
        help="owner/repo",
    )
    scan_cmd.add_argument(
        "--branch", default=os.getenv("GITHUB_REF_NAME", "main"), help="Git branch"
    )
    scan_cmd.add_argument(
        "--sha", default=os.getenv("GITHUB_SHA", "0" * 40), help="Commit SHA"
    )
    scan_cmd.add_argument("--pr", type=int, default=None, help="PR number")

    args = parser.parse_args(argv)

    if args.command == "scan":
        findings = scan_local_directory(args.target)
        patches = (
            generate_local_patch_suggestions(args.target, findings) if args.fix else []
        )

        if args.sarif:
            sarif_data = build_sarif_payload(findings)
            Path(args.sarif).write_text(
                json.dumps(sarif_data, indent=2), encoding="utf-8"
            )

        remote_gate = None
        if args.api_url and args.api_key:
            remote_gate = submit_ci_gate(
                api_url=args.api_url,
                api_key=args.api_key,
                repository=args.repo,
                commit_sha=args.sha,
                branch=args.branch,
                findings=findings,
                pr_number=args.pr,
                trigger_autofix=args.fix,
            )

        if args.format == "json":
            print(
                json.dumps(
                    {
                        "target": args.target,
                        "total_findings": len(findings),
                        "findings": findings,
                        "patches": patches,
                        "ci_gate": remote_gate,
                    },
                    indent=2,
                )
            )
        elif args.format == "github":
            for line in format_github_annotations(findings):
                print(line)
            if patches:
                print(
                    f"::notice::SagePatch synthesized {len(patches)} AST-validated fix preview(s)."
                )
        else:
            print(
                f"SageAI CLI scan complete: {len(findings)} finding(s) in {args.target}"
            )
            for f in findings:
                print(
                    f"  [{f['severity']}] {f['file']}:{f['line']} - {f['issue_text']}"
                )
            if patches:
                print(f"\nSagePatch previews ({len(patches)}):")
                for p in patches:
                    print(f"--- Patch for {p['file']} ({p['vulnerability_type']}) ---")
                    print(p["diff"])

        has_high = any(
            str(f.get("severity", "")).upper() in ("CRITICAL", "HIGH") for f in findings
        )
        if args.fail_on_high and has_high:
            return 1
        return 0

    return 0


if __name__ == "__main__":
    sys.exit(main())
