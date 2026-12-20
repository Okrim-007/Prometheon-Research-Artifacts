"""Execution settings of the oracles that run delivered programs, and process-tree termination."""
from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

BASE_PYTHON = sys.executable      # interpreter from which the application environments are built (3.11)
BROWSER_PYTHON = sys.executable   # interpreter that has Playwright (TEST-4); Google Chrome must be installed
ENVIRONMENTS = Path("application_environments")  # cache of the built environments
ALLOW_INSTALL = False             # building an environment downloads and installs packages; off unless asked for


def venv_python(env: Path) -> Path:
    return env / ("Scripts/python.exe" if os.name == "nt" else "bin/python")


def kill_tree(proc: subprocess.Popen) -> None:
    """Terminate a program and its children. The python.exe of a Windows environment is a launcher: killing
    it alone leaves the real interpreter running and holding the pipes and the port."""
    if os.name == "nt":
        subprocess.run(["taskkill", "/PID", str(proc.pid), "/T", "/F"], capture_output=True)
    else:
        subprocess.run(["pkill", "-KILL", "-P", str(proc.pid)], capture_output=True)
        proc.kill()
