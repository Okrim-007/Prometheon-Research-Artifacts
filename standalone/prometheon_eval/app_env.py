"""
Per-application evaluation environment.

Prometheon delivers source code for a later build, with installation
instructions; the environment is built by whoever installs the application.
The functional checks therefore build that environment for each application
instead of judging it in whatever interpreter happens to be at hand:

  1. inventory: the third-party distributions the program imports (contract C2);
  2. a virtual environment on the base interpreter
     (archived results: Python 3.11), with those distributions and the ones the delivery's
     requirements files name installed (unpinned); environments
     are cached by the sorted set of distributions, each
     with the `pip freeze` that was installed and the pip log;
  3. the functional verdict is judged in that environment.

Separately, a deliverable verdict records whether the delivery tells the
installer what to install: every inventoried distribution is named in a
requirements file or a `pip install` instruction of the delivery (application
tree, or the code fragment's notes, usage and run command). An application
whose dependencies are undeclared therefore no longer counts as not runnable;
the missing instruction is reported as a defect of the delivery instead.

A distribution that cannot be installed (no such package) leaves the program
not runnable, as before.
"""
from __future__ import annotations

import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

from . import host
from .environment import NAME, deliverable, normalise
from .sandbox_env import home_directories, system_environment


def env_python(dists: list[str]) -> tuple[Path | None, list[str]]:
    """Interpreter of a cached environment with exactly these distributions; the second value
    lists distributions that could not be installed."""
    key = hashlib.sha256(" ".join(sorted(dists)).encode()).hexdigest()[:12]
    env = host.ENVIRONMENTS / key
    py = host.venv_python(env)
    meta = env / "appenv.json"
    if meta.exists():
        m = json.loads(meta.read_text(encoding="utf-8"))
        return py, m["failed"]
    if not host.ALLOW_INSTALL:
        raise SystemExit(f"environment {key} is missing ({', '.join(dists) or 'no packages'}); --allow-install builds it from the package index")
    host.ENVIRONMENTS.mkdir(parents=True, exist_ok=True)
    clean = {**system_environment(), **home_directories(host.ENVIRONMENTS / "_home")}  # no credentials of the caller
    subprocess.run([str(host.BASE_PYTHON), "-m", "venv", "--clear", str(env)], check=True, capture_output=True, env=clean)
    failed: list[str] = []
    log = []
    if dists:
        r = subprocess.run([str(py), "-m", "pip", "install", "--disable-pip-version-check", *dists],
                           capture_output=True, text=True, env=clean)
        log.append(r.stdout + r.stderr)
        if r.returncode != 0:  # find which ones cannot be installed
            for d in dists:
                r1 = subprocess.run([str(py), "-m", "pip", "install", "--disable-pip-version-check", d],
                                    capture_output=True, text=True, env=clean)
                log.append(r1.stdout + r1.stderr)
                if r1.returncode != 0:
                    failed.append(d)
    freeze = subprocess.run([str(py), "-m", "pip", "freeze"], capture_output=True, text=True, env=clean).stdout
    (env / "pip_log.txt").write_text("\n".join(log), encoding="utf-8")
    meta.write_text(json.dumps({"distributions": sorted(dists), "failed": failed, "freeze": freeze.splitlines()},
                               indent=2), encoding="utf-8")
    return py, failed


def requirement_names(app: Path) -> set[str]:
    """Distributions named in the delivery's requirements files (standard-library names skipped)."""
    names = set()
    for f in app.rglob("requirements*.txt"):
        for line in f.read_text(encoding="utf-8", errors="replace").splitlines():
            m = re.match(r"\s*" + NAME, line.split("#", 1)[0])
            if m and m.group(1).lower() not in sys.stdlib_module_names:
                names.add(normalise(m.group(1)))
    return names


def prepare(app: Path, fragment: dict | None = None) -> dict:
    """Inventory plus the environment's interpreter: {'python', 'failed', 'installed', **inventory}.
    The environment is what an installer following the delivery would build, plus what it lacks:
    the requirements the delivery names and the third-party imports of the inventory."""
    inv = deliverable(app, fragment)
    installed = sorted(set(inv["environment"]) | requirement_names(app))
    py, failed = env_python(installed)
    return {**inv, "python": str(py), "failed": failed, "installed": installed}
