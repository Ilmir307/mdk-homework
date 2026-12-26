"""Real process boundaries, exit codes and state across invocations."""

import subprocess
import sys
from pathlib import Path


def invoke(database, *arguments):
    return subprocess.run(
        [sys.executable, str(Path(__file__).with_name("main.py")),
         "--database", str(database), *arguments],
        capture_output=True, text=True, encoding="utf-8",
    )


def test_cli_lifecycle(tmp_path):
    db = tmp_path / "cli.sqlite3"
    result = invoke(db, "create", "demo-1", "Анна", "2", "125.50")
    assert result.returncode == 0 and result.stdout.strip() == "ID: 1"
    assert "NEW" in invoke(db, "list").stdout
    assert "0.00 RUB" in invoke(db, "total").stdout
    assert invoke(db, "status", "1", "CONFIRMED").returncode == 0
    assert "251.00 RUB" in invoke(db, "total").stdout
    assert invoke(db, "status", "1", "CANCELLED").returncode == 0
    assert "0.00 RUB" in invoke(db, "total").stdout


def test_cli_rejects_without_changes(tmp_path):
    db = tmp_path / "invalid.sqlite3"
    result = invoke(db, "create", "k", "Анна", "0", "10")
    assert result.returncode == 1 and "Ошибка:" in result.stderr
    assert invoke(db, "list").stdout == ""
    malformed = invoke(db, "create", "k", "Анна", "abc", "10")
    assert malformed.returncode == 2
    assert invoke(db, "list").stdout == ""
