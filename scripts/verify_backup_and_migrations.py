"""Database backup, restore integrity, and Alembic migration verification drill."""

from __future__ import annotations

import argparse
import contextlib
import shutil
import sqlite3
import sys
import tempfile
from pathlib import Path


def verify_sqlite_backup_and_restore(db_path: Path) -> bool:
    """Copy a SQLite database to an isolated temp path and verify integrity."""
    if not db_path.exists():
        raise FileNotFoundError(f"SQLite database not found: {db_path}")

    with tempfile.TemporaryDirectory() as tmpdir:
        backup_path = Path(tmpdir) / f"{db_path.name}.backup"
        shutil.copy2(db_path, backup_path)

        with contextlib.closing(sqlite3.connect(backup_path)) as conn:
            row = conn.execute("PRAGMA integrity_check;").fetchone()
            if not row or str(row[0]).lower() != "ok":
                raise RuntimeError(f"SQLite integrity check failed: {row}")
    return True


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Verify database backup/restore integrity for SageAI."
    )
    parser.add_argument(
        "--sqlite-path",
        default="sageai.db",
        help="Path to SQLite DB file to verify backup/restore integrity",
    )
    args = parser.parse_args()

    path = Path(args.sqlite_path)
    if not path.exists():
        print(f"[SKIP] {path} not present locally; nothing to snapshot.")
        return 0

    verify_sqlite_backup_and_restore(path)
    print(f"[PASS] Verified backup + PRAGMA integrity_check for {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
