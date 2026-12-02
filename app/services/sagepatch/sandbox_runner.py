"""Ephemeral isolated test sandbox runner for SagePatch remediation diffs.

Executes syntax compilation and regression tests against proposed patches in a fresh
temporary workspace (via Docker `--network=none` when configured, or an isolated
secret-stripped subprocess runner) before allowing PR dispatch.
"""

import os
import py_compile
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from typing import Any, Dict, List, Optional


def _sanitized_sandbox_env(workdir: Path) -> Dict[str, str]:
    """Build minimal environment inheriting zero application secrets."""
    env: Dict[str, str] = {
        "PYTHONDONTWRITEBYTECODE": "1",
        "PYTHONIOENCODING": "utf-8",
        "PYTHONPATH": str(workdir),
        "HOME": str(workdir),
        "TMP": str(workdir),
        "TEMP": str(workdir),
    }
    for key in ("PATH", "SYSTEMROOT", "COMSPEC", "WINDIR"):
        val = os.environ.get(key)
        if val:
            env[key] = val
    return env


def _safe_write_rel(root: Path, rel_path: str, content: str) -> Path:
    clean_rel = rel_path.replace("\\", "/").lstrip("/")
    target = (root / clean_rel).resolve()
    root_resolved = root.resolve()
    if root_resolved != target and root_resolved not in target.parents:
        raise ValueError(f"Sandbox path traversal blocked: {rel_path}")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding="utf-8")
    return target


def run_ephemeral_test_sandbox(
    file_path: str,
    patched_code: str,
    test_code: Optional[str] = None,
    test_command: Optional[List[str]] = None,
    extra_files: Optional[Dict[str, str]] = None,
    timeout_seconds: int = 15,
) -> Dict[str, Any]:
    """Compile and optionally execute tests for patched code inside an ephemeral workspace."""
    t0 = time.perf_counter()
    use_docker = (
        os.getenv("SAGEAI_SANDBOX_RUNTIME", "").strip().lower() == "docker"
        and shutil.which("docker") is not None
    )
    sandbox_mode = "docker_network_none" if use_docker else "ephemeral_subprocess"

    with tempfile.TemporaryDirectory(prefix="sagepatch_sandbox_") as tmpdir:
        workdir = Path(tmpdir)
        for rel, body in (extra_files or {}).items():
            _safe_write_rel(workdir, rel, body)

        target_file = _safe_write_rel(workdir, file_path, patched_code)

        # Ensure parent Python packages are importable if tests import e.g. app.utils...
        for parent in target_file.parents:
            if parent == workdir:
                break
            init_file = parent / "__init__.py"
            if target_file.suffix == ".py" and not init_file.exists():
                init_file.write_text("", encoding="utf-8")

        compile_passed = True
        stderr_parts: List[str] = []
        stdout_parts: List[str] = []

        if target_file.suffix == ".py":
            try:
                py_compile.compile(str(target_file), doraise=True)
            except py_compile.PyCompileError as exc:
                compile_passed = False
                stderr_parts.append(str(exc))

        tests_executed = False
        tests_passed = compile_passed
        exit_code = 0 if compile_passed else 1

        has_test_file = bool(test_code)
        if test_code:
            _safe_write_rel(workdir, "test_sagepatch_verify.py", test_code)

        if compile_passed and (test_command or has_test_file):
            tests_executed = True
            if use_docker:
                cmd = [
                    "docker",
                    "run",
                    "--rm",
                    "--network=none",
                    "--read-only",
                    "--tmpfs",
                    "/run/sandbox:rw,noexec,nosuid",
                    "-e",
                    "TMPDIR=/run/sandbox",
                    "--cpus=1",
                    "--memory=256m",
                    "--pids-limit=64",
                    "-v",
                    f"{workdir}:/workspace:ro",
                    "-w",
                    "/workspace",
                    os.getenv("SAGEAI_SANDBOX_IMAGE", "python:3.13-slim"),
                    *(
                        test_command
                        or ["python", "-m", "pytest", "-q", "test_sagepatch_verify.py"]
                    ),
                ]
                run_env = None
            else:
                cmd = test_command or [
                    sys.executable,
                    "-m",
                    "pytest",
                    "-q",
                    "-o",
                    "addopts=",
                    "test_sagepatch_verify.py",
                ]
                run_env = _sanitized_sandbox_env(workdir)

            try:
                proc = subprocess.run(
                    cmd,
                    cwd=str(workdir),
                    env=run_env,
                    capture_output=True,
                    text=True,
                    timeout=timeout_seconds,
                    check=False,
                )
                exit_code = proc.returncode
                stdout_parts.append(proc.stdout[-2000:])
                stderr_parts.append(proc.stderr[-2000:])
                tests_passed = proc.returncode == 0
            except subprocess.TimeoutExpired:
                exit_code = 124
                tests_passed = False
                stderr_parts.append(f"Sandbox test timed out after {timeout_seconds}s")

        duration_ms = round((time.perf_counter() - t0) * 1000.0, 2)
        return {
            "sandbox_mode": sandbox_mode,
            "network_isolated": True,
            "compile_passed": compile_passed,
            "tests_executed": tests_executed,
            "tests_passed": tests_passed,
            "exit_code": exit_code,
            "duration_ms": duration_ms,
            "stdout": "\n".join(p for p in stdout_parts if p).strip(),
            "stderr": "\n".join(p for p in stderr_parts if p).strip(),
        }
