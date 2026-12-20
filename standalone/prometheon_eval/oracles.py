"""Run the functional and security oracles again over archived runs. Contracts C9, C10.

python -m prometheon_eval.oracles functional|security --runs <evidence root> --out <directory> --envs <directory>
       [--overlay <derivatives>] [--labels a,b] [--tests TEST-1,TEST-5] [--base-python <3.11>] [--browser-python <python>]

Executes programs that were written by language models and that nobody reviewed. Each process runs in the sandbox of
sandbox_env.py: no variables of the caller, no outside network, no files outside its directory, no other programs. The
sandbox is checked first; if a check fails, nothing is executed. It is no barrier against hostile code: see its limits.
Application environments must exist below --envs; --allow-install builds missing ones from the package index (versions
not pinned; installing a package can execute its code, outside the sandbox).
Writes <out>/<label>/functional.json or security_functional.json; the evidence is not changed.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from . import app_env, catalogue, functional, host, sandbox_env, security
from .evidence import Evidence


def main() -> int:
    ap = argparse.ArgumentParser(prog="prometheon_eval.oracles")
    ap.add_argument("oracle", choices=["functional", "security"])
    ap.add_argument("--runs", required=True)
    ap.add_argument("--overlay")
    ap.add_argument("--out", required=True, type=Path)
    ap.add_argument("--envs", required=True, type=Path)
    ap.add_argument("--labels")
    ap.add_argument("--tests")
    ap.add_argument("--base-python", default=host.BASE_PYTHON)
    ap.add_argument("--browser-python", default=host.BROWSER_PYTHON)
    ap.add_argument("--allow-install", action="store_true")
    args = ap.parse_args()
    host.BASE_PYTHON, host.BROWSER_PYTHON, host.ENVIRONMENTS = args.base_python, args.browser_python, args.envs.resolve()
    host.ALLOW_INSTALL = args.allow_install
    failed = [k for k, ok in sandbox_env.self_test(str(host.BASE_PYTHON)).items() if ok is not True]
    if failed:
        print("the sandbox does not work here, nothing was executed:", "; ".join(failed), file=sys.stderr)
        return 2
    args.out.mkdir(parents=True, exist_ok=True)
    refused = sandbox_env.LOG = args.out / f"refused_{args.oracle}.txt"
    ev = Evidence(args.runs, args.overlay)
    checks = functional.CHECKS if args.oracle == "functional" else security.CHECKS
    tests = set(args.tests.split(",")) if args.tests else set(checks)
    name = "functional.json" if args.oracle == "functional" else "security_functional.json"
    for label in args.labels.split(",") if args.labels else catalogue.all_labels():
        rows = []
        for run_dir in ev.run_dirs(label):
            result = ev.json(run_dir / "result.json")
            test = result["test_id"]
            if test not in checks or test not in tests:
                continue
            app, fragment = run_dir / "generated_app", ev.fragment(run_dir)
            info = app_env.prepare(app, fragment) if app.exists() else {}
            extra = {}
            refused.write_text("", encoding="utf-8")
            if args.oracle == "functional":
                outcome, detail = functional.judge(test, label, run_dir, fragment, info)
            else:
                outcome, detail, extra = security.judge(test, run_dir, fragment, info)
            rows.append({"rep": result["rep"], "test_id": test, "paper_status": result["paper_status"],
                         "functional": outcome, "detail": detail, **extra, "deliverable": info.get("deliverable"),
                         "undeclared": info.get("undeclared", []), "environment": info.get("environment", []),
                         "refused_by_sandbox": sorted(set(refused.read_text(encoding="utf-8").splitlines()))})
            print(f"{label} rep{result['rep']} {test}: {outcome} ({detail})", flush=True)
        (args.out / label).mkdir(parents=True, exist_ok=True)
        (args.out / label / name).write_text(json.dumps(rows, indent=2), encoding="utf-8")
    refused.unlink(missing_ok=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
