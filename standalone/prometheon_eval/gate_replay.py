"""Replay of the pre-execution governance gate over archived initial plans. Contract C6.

The decision logic is entirely in the published ErgoAI knowledge base (prometheon_gate.ergo and the corpus);
this module only rebuilds the planned frames from the archived artifacts, writes them as facts, runs ErgoAI
and reads its report. A replay is a retrospective check. The gate was not active when the runs were generated.

Needs ErgoAI 3.0: environment variables ERGOROOT (directory with runergo) and XSB_BIN (XSB binaries)."""
from __future__ import annotations

import os
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

from .evidence import Evidence

KB_FILES = ("prometheon_gate.ergo", "prometheon_wi_full.ergo", "prometheon_wi_status.ergo",
            "prometheon_governance_rules.ergo")
# Error classes a run can raise (an input of the gate, stated here as data).
ERROR_CLASSES = ("entrypoint_not_invocable", "import_error", "module_design_structure_mismatch", "name_error",
                 "runtime_error", "structure_mismatch", "syntax_error", "timeout", "type_error", "unknown")


def initial_plan(ev: Evidence, run_dir: Path) -> list[dict] | None:
    """Planned frames in execution order: the frame dispatched first, then the frames still pending in the
    first stack snapshot (the highest sequence number runs next). None without both artifacts."""
    runtime = run_dir / "artifacts" / "runtime"
    request, snapshot = (ev.json(runtime / f"{n}_0000.json") for n in ("llm_action_request", "interrupt_stack"))
    if request is None or snapshot is None:
        return None
    action = request["action"]
    frames = [(action["metadata"]["development_action_type"], action["input_artifacts"],
               action["expected_output_kind"], action["frame_id"])]
    for f in sorted(snapshot["frames"], key=lambda f: f["sequence"], reverse=True):
        frames.append((f["action_type"], f["input_artifacts"], f["expected_output_kind"], f["frame_id"]))
    return [{"action_type": a, "inputs": [i.removesuffix(".json") for i in inputs], "output": o, "frame_id": fid,
             "position": n} for n, (a, inputs, o, fid) in enumerate(frames, 1)]


def to_facts(plan: list[dict], error_classes=ERROR_CLASSES) -> str:
    def symbol(s):
        if not re.fullmatch(r"[a-z][a-z0-9_]*", s):
            raise ValueError(f"not an ErgoAI symbol: {s!r}")
        return s
    lines = []
    for f in plan:
        lines.append(f"planned_frame({f['position']}, {symbol(f['action_type'])}, {symbol(f['output'])}).")
        lines += [f"frame_input({f['position']}, {symbol(i)})." for i in f["inputs"]]
    lines += [f"raises_error({symbol(c)})." for c in error_classes]
    # rules that never hold: they declare the predicates when a plan or a list is empty
    lines += ["planned_frame(0, none, none) :- \\false.", "frame_input(0, none) :- \\false.",
              "raises_error(none) :- \\false."]
    return "\n".join(lines) + "\n"


def run_gate(plan: list[dict], kb: Path, timeout: int = 300) -> dict:
    """{'status': passed|violated|reasoner_error, 'violations': [...]} for a plan and a knowledge base."""
    ergoroot = Path(os.environ["ERGOROOT"])
    runergo = next(p for p in (ergoroot / "runergo.bat", ergoroot / "runergo") if p.exists())
    env = dict(os.environ)
    env["PATH"] = os.pathsep.join([str(ergoroot), env.get("XSB_BIN", ""), env.get("PATH", "")])
    with tempfile.TemporaryDirectory(prefix="gate_", ignore_cleanup_errors=True) as work:
        for name in KB_FILES:
            shutil.copy(Path(kb) / name, work)
        Path(work, "prometheon_gate_facts.ergo").write_text(to_facts(plan), encoding="utf-8")
        done = subprocess.run(f'"{runergo}" --noprompt --quietload -e "load{{prometheon_gate}}."', cwd=work, env=env,
                              shell=True, stdin=subprocess.DEVNULL, capture_output=True, text=True,
                              encoding="utf-8", errors="replace", timeout=timeout)
    return read_report(done.stdout + done.stderr)


def read_report(output: str) -> dict:
    """Lines KIND|a|b|c written by the knowledge base; a report is complete only with its DONE line."""
    records = [line.strip().split("|") for line in output.splitlines() if re.match(r"\s*[A-Z]+\|", line)]
    if not any(r[0] == "DONE" for r in records) or "++Error" in output or re.search(r"\bError\[", output):
        return {"status": "reasoner_error", "violations": [], "output": output[-2000:]}
    violations = sorted((r[1:4] for r in records if r[0] == "VIOLATION"))
    return {"status": "violated" if violations else "passed",
            "violations": [dict(zip(("property", "subject", "detail"), v)) for v in violations]}
