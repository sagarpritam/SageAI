"""Database backup, restore integrity, and Alembic migration rollback verification drill."""

from __future__ import annotations

import argparse
import contextlib
import os
import shutil
import sqlite3
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def _snapshot_sqlite(src_path: Path, dst_path: Path) -> None:
    """Create a WAL-consistent SQLite backup using sqlite3's online backup API."""
    with (
        contextlib.closing(sqlite3.connect(src_path)) as src_conn,
        contextlib.closing(sqlite3.connect(dst_path)) as dst_conn,
    ):
        src_conn.backup(dst_conn)


def verify_sqlite_backup_and_restore(db_path: Path) -> bool:
    """Copy a SQLite database to an isolated temp path and verify integrity."""
    if not db_path.exists():
        raise FileNotFoundError(f"SQLite database not found: {db_path}")

    with tempfile.TemporaryDirectory() as tmpdir:
        backup_path = Path(tmpdir) / f"{db_path.name}.backup"
        _snapshot_sqlite(db_path, backup_path)

        with contextlib.closing(sqlite3.connect(backup_path)) as conn:
            row = conn.execute("PRAGMA integrity_check;").fetchone()
            if not row or str(row[0]).lower() != "ok":
                raise RuntimeError(f"SQLite integrity check failed: {row}")
    return True


def verify_backup_restore_roundtrip(db_path: Path) -> bool:
    """Verify sentinel data survives WAL-safe backup, simulated data loss, and restore."""
    verify_sqlite_backup_and_restore(db_path)

    sentinel_id = "backup-drill-001"
    sentinel_token = "restored-integrity-token"
    with tempfile.TemporaryDirectory() as tmpdir:
        backup_path = Path(tmpdir) / f"{db_path.name}.snapshot"

        # Create a dedicated drill row, snapshot via sqlite backup(), delete row, and restore.
        with contextlib.closing(sqlite3.connect(db_path)) as conn:
            conn.execute(
                "CREATE TABLE IF NOT EXISTS _backup_restore_drill "
                "(id TEXT PRIMARY KEY, token TEXT NOT NULL)"
            )
            conn.execute(
                "INSERT OR REPLACE INTO _backup_restore_drill (id, token) VALUES (?, ?)",
                (sentinel_id, sentinel_token),
            )
            conn.commit()

        _snapshot_sqlite(db_path, backup_path)

        with contextlib.closing(sqlite3.connect(db_path)) as conn:
            conn.execute(
                "DELETE FROM _backup_restore_drill WHERE id = ?", (sentinel_id,)
            )
            conn.commit()
            gone = conn.execute(
                "SELECT id FROM _backup_restore_drill WHERE id = ?", (sentinel_id,)
            ).fetchone()
            if gone is not None:
                raise RuntimeError(
                    "Failed to simulate primary data loss prior to restore"
                )

        for suffix in ("-wal", "-shm"):
            sidecar = Path(f"{db_path}{suffix}")
            if sidecar.exists():
                sidecar.unlink()
        shutil.copy2(backup_path, db_path)

        with contextlib.closing(sqlite3.connect(db_path)) as conn:
            row = conn.execute("PRAGMA integrity_check;").fetchone()
            if not row or str(row[0]).lower() != "ok":
                raise RuntimeError(f"Restored SQLite integrity check failed: {row}")
            restored = conn.execute(
                "SELECT token FROM _backup_restore_drill WHERE id = ?",
                (sentinel_id,),
            ).fetchone()
            if not restored or restored[0] != sentinel_token:
                raise RuntimeError("Sentinel row missing after backup restore")
            conn.execute("DROP TABLE IF EXISTS _backup_restore_drill")
            conn.commit()
    return True


def _run_alembic(db_url: str, *args: str) -> None:
    env = os.environ.copy()
    env["DATABASE_URL"] = db_url
    proc = subprocess.run(
        [sys.executable, "-m", "alembic", *args],
        cwd=str(ROOT),
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    if proc.returncode != 0:
        raise RuntimeError(
            f"alembic {' '.join(args)} failed (code {proc.returncode}):\n"
            f"{proc.stderr}\n{proc.stdout}"
        )


def run_migration_and_rollback_drill() -> bool:
    """Run clean upgrade head -> check -> backup/restore -> downgrade -1 -> re-upgrade."""
    with tempfile.TemporaryDirectory(prefix="sageai_relgate_") as tmpdir:
        db_file = Path(tmpdir) / "release_gate.db"
        db_url = f"sqlite:///{db_file.as_posix()}"

        _run_alembic(db_url, "upgrade", "head")
        _run_alembic(db_url, "check")
        verify_backup_restore_roundtrip(db_file)
        _run_alembic(db_url, "downgrade", "-1")
        _run_alembic(db_url, "upgrade", "head")
        _run_alembic(db_url, "check")
    return True


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Verify database backup/restore integrity and migration rollback."
    )
    parser.add_argument(
        "--sqlite-path",
        default="sageai.db",
        help="Path to SQLite DB file to verify backup/restore integrity",
    )
    parser.add_argument(
        "--run-migration-drill",
        action="store_true",
        help="Run isolated Alembic upgrade -> backup/restore -> downgrade -1 -> upgrade gate.",
    )
    args = parser.parse_args(argv)

    if args.run_migration_drill:
        run_migration_and_rollback_drill()
        print("[PASS] Backup/restore roundtrip + Alembic upgrade/downgrade gate passed")
        return 0

    path = Path(args.sqlite_path)
    if not path.exists():
        print(f"[SKIP] {path} not present locally; nothing to snapshot.")
        return 0

    verify_sqlite_backup_and_restore(path)
    print(f"[PASS] Verified backup + PRAGMA integrity_check for {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
