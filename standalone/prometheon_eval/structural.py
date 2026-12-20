"""Structural criterion of the test suite: does a delivery have the required files and does it start? Contract C8.

`judge` derives the verdict from a delivery and the recorded execution. Nothing is executed here."""
from __future__ import annotations

import os
from pathlib import Path

TIME_LIMIT = 20  # seconds; a program that still runs is waiting for its user and counts as started
PREFERRED = ("main.py", "cli.py", "app.py")
PERSISTENCE = ("sqlite3.connect", "open(", "json.dump", "json.load", ".db", "shelve", "pickle", "csv.writer", "csv.reader")


def count_files(app: Path) -> int:
    return sum(len(files) for _, _, files in os.walk(app))


def has_persistence_code(app: Path) -> bool:
    return any(p in f.read_text(encoding="utf-8", errors="ignore") for f in app.rglob("*.py") for p in PERSISTENCE)


def find_entry_point(app: str, python: str):
    """(command, through a shell?, working directory) or None: run_app.bat, then main/cli/app.py in the root,
    then in src/, then those names anywhere, then any Python file."""
    if os.path.exists(os.path.join(app, "run_app.bat")):
        return os.path.join(app, "run_app.bat"), True, app
    for name in PREFERRED:
        if os.path.exists(os.path.join(app, name)):
            return [python, name], False, app
    for name in PREFERRED:
        if os.path.exists(os.path.join(app, "src", name)):
            return [python, "-m", "src." + name[:-3]], False, app
    preferred, others = [], []
    for root, dirs, files in os.walk(app):
        dirs[:] = [d for d in dirs if d != "__pycache__"]
        for f in files:
            if f.endswith(".py"):
                (preferred if f in PREFERRED else others).append(os.path.relpath(os.path.join(root, f), app))
    if not (preferred or others):
        return None
    best = (preferred or others)[0].replace("\\", "/")
    return ([python, "-m", best[:-3].replace("/", ".")] if "/" in best else [python, best]), False, app


def judge(test: dict, app: Path, execution: dict | None, file_count: int | None = None) -> tuple[str, str | None]:
    """(PASS or FAIL, reason of a static failure). `test` is the entry of the test suite."""
    expected = test["expected"]
    if not app.is_dir():
        return "FAIL", None
    files = count_files(app) if file_count is None else file_count
    if files < expected["files_min"]:
        return "FAIL", f"file_count {files} < files_min {expected['files_min']}"
    if expected["multi_file"] and files < 2:
        return "FAIL", "multi_file required but file_count < 2"
    if expected["requires_persistence"] and not has_persistence_code(app):
        return "FAIL", "requires_persistence but no .json/.db/.txt found"
    if not test["validation"]["must_run"]:
        return "PASS", None
    if not (execution or {}).get("executed"):
        return "FAIL", None
    # a timeout or exit 0 (also without output: an interactive program) counts as started
    return ("PASS" if execution.get("timeout") or execution.get("exit_code") == 0 else "FAIL"), None
