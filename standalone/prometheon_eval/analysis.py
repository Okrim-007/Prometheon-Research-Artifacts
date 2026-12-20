"""Aggregates over the archived runs (Tables 2-5 and the text of Section 5). Contract C3.

Recomputed here: every count, rate, cost sum, failure category, token mean, the static invocation check, the
detection table. Taken as recorded observations: the structural status, the pipeline exit code and proof flags
(result.json) and the oracle outcomes (functional.json, security_functional.json); re-deriving the oracle
outcomes is the task of the oracle components."""
from __future__ import annotations

import statistics
from collections import Counter, defaultdict

from . import catalogue
from .entrypoint import fragment_invocation
from .evidence import Evidence

CHECKED = ("pass", "fail", "not_runnable")  # not_drivable runs are outside the functional domain


def load_rows(ev: Evidence, labels: list[str]) -> list[dict]:
    rows = []
    for label in labels:
        oracle = ev.oracle_rows(label)
        for run_dir in ev.run_dirs(label):
            row = ev.json(run_dir / "result.json")
            seen = oracle.get((row["rep"], row["test_id"]), {})
            row.update(functional=seen.get("functional"), deliverable=seen.get("deliverable"),
                       undeclared=seen.get("undeclared", []), environment=seen.get("environment", []), dir=run_dir)
            rows.append(row)
    return rows


def passed(row: dict) -> bool:
    return row["paper_status"] == "PASS"  # archived field name of the structural criterion


def exit_code(row: dict):
    return row["pipeline"].get("pipeline_exit")


def checked(rows: list[dict]) -> list[dict]:
    return [r for r in rows if r["functional"] in CHECKED]


def failure_category(ev: Evidence, row: dict) -> str | None:
    code = exit_code(row)
    if passed(row) and code == 0:
        return None
    if code == 1:
        return "model output not valid JSON (frame failed)"
    if code == 3:
        diagnosis = ev.json(row["dir"] / "artifacts" / "runtime" / "execution_diagnosis.json", {})
        return f"recovery exhausted: {diagnosis.get('error_class', 'unknown')}"
    return None if passed(row) else f"structural criterion: {row.get('fail_reason') or 'execution'}"


def frame_tokens(ev: Evidence, row: dict) -> dict[str, list[int]]:
    """[input tokens, output tokens, calls] per frame kind of one run."""
    runtime = row["dir"] / "artifacts" / "runtime"
    kind_of = {}
    for request in runtime.glob("llm_action_request_*.json"):
        number = request.stem.rpartition("_")[2]
        kind_of[f"llm_action_result_{number}"] = ev.json(request)["action"]["expected_output_kind"]
    totals: dict[str, list[int]] = defaultdict(lambda: [0, 0, 0])
    for call in row.get("calls") or []:
        name = call["call"]
        kind = kind_of.get(name, name.replace("deliberation_", "deliberation:"))
        for i, amount in enumerate((call["input_tokens"], call["output_tokens"], 1)):
            totals[kind][i] += amount
    return totals


def summarise_series(ev: Evidence, rows: list[dict]) -> dict:
    in_domain = checked(rows)
    by_rep, tokens = defaultdict(list), defaultdict(lambda: [0, 0, 0])
    for r in rows:
        by_rep[r["rep"]].append(passed(r))
        for kind, amounts in frame_tokens(ev, r).items():
            tokens[kind] = [a + b for a, b in zip(tokens[kind], amounts)]
    static = [v for v in (fragment_invocation(ev.fragment(r["dir"])) for r in rows) if v is not None]
    return {
        "runs": len(rows),
        "structural_pass": sum(map(passed, rows)),
        "pipeline_exit0": sum(exit_code(r) == 0 for r in rows),
        "functional": dict(Counter(r["functional"] or "not checked" for r in rows)),
        "functional_pass": sum(r["functional"] == "pass" for r in in_domain),
        "functional_checked": len(in_domain),
        "per_rep_structural_rate": [sum(v) / len(v) for v in by_rep.values()],
        "usd": sum(r["usage"]["usd"] for r in rows),
        "failure_categories": dict(Counter(c for c in (failure_category(ev, r) for r in rows) if c)),
        "uninvoked_entry": {"count": sum(not ok for ok, _ in static), "of": len(static)},
        "proof_deferred": sum(bool(r["pipeline"].get("execution_proof_deferred")) for r in rows),
        "proof_usage_liveness": sum(r["pipeline"].get("execution_proof_liveness_kind") == "usage" for r in rows),
        "tokens_per_kind": {k: {"input": v[0], "output": v[1], "calls": v[2]} for k, v in tokens.items()},
    }


def summarise_baseline(rows: list[dict]) -> dict:
    in_domain = checked(rows)
    return {
        "runs": len(rows), "structural_pass": sum(map(passed, rows)),
        "functional_pass": sum(r["functional"] == "pass" for r in in_domain), "functional_checked": len(in_domain),
        "usd": sum(r["usage"]["usd"] for r in rows),
        # the first word of the recorded reason names the criterion
        "structural_fail_reasons": dict(Counter((r.get("fail_reason") or "").split(" ")[0] for r in rows if not passed(r))),
        "functional": dict(Counter(r["functional"] or "not checked" for r in rows)),
    }


def summarise_deliverable(rows: list[dict]) -> dict:
    importing = [r for r in rows if r["deliverable"] and r["environment"]]
    missing = [r for r in importing if r["deliverable"] == "undeclared_dependencies"]
    return {"importing": len(importing), "undeclared": len(missing),
            "distributions": dict(Counter(d for r in missing for d in r["undeclared"]))}


def per_test(rows: list[dict]) -> dict:
    out = {}
    for t in catalogue.TESTS:
        of_test = [r for r in rows if r["test_id"] == t]
        out[t] = {"runs": len(of_test), "structural_pass": sum(map(passed, of_test)),
                  "functional": dict(Counter(r["functional"] for r in of_test if r["functional"]))}
    return out


def detection(rows: list[dict]) -> dict:
    """The pipeline's own verdict (exit 3 = recovery exhausted) against the functional outcome."""
    good = [r for r in checked(rows) if r["functional"] == "pass"]
    bad = [r for r in checked(rows) if r["functional"] != "pass"]

    def signals_success(r):
        p = r["pipeline"]
        return (p.get("pipeline_exit") == 0 and p.get("execution_proof_valid")
                and not p.get("execution_proof_deferred"))
    return {"detected": sum(exit_code(r) == 3 for r in bad), "defects": len(bad),
            "false_alarms": sum(exit_code(r) == 3 for r in good), "correct": len(good),
            "deferred": sum(bool(r["pipeline"].get("execution_proof_deferred")) for r in rows),
            "signal_correct": sum(map(bool, map(signals_success, good))),
            "signal": sum(map(bool, map(signals_success, good + bad)))}


def analyse(ev: Evidence) -> dict:
    out = {"series": {}, "baselines": {}, "ablation": {}, "deliverable": {}, "per_test": {}, "detection": {}}
    for name, labels in catalogue.PIPELINE.items():
        rows = load_rows(ev, labels)
        if not rows:
            continue
        out["series"][name] = summarise_series(ev, rows)
        out["deliverable"][name] = summarise_deliverable(rows)
        out["per_test"][name] = per_test(rows)
        out["detection"][name] = detection(rows)
        # The ablation was run once per model, at freeze-2; it is listed next to every series of the model.
        ablation = catalogue.ABLATION.get(name.split(" (")[0])
        out["ablation"][name] = {
            "official": [r["paper_status"] for r in rows if r["test_id"] == "TEST-4"],
            "stdlib": [r["paper_status"] for r in load_rows(ev, [ablation])] if ablation else []}
    for model, label in catalogue.BASELINE.items():
        rows = load_rows(ev, [label])
        if rows:
            out["baselines"][model] = summarise_baseline(rows)
            out["deliverable"][f"Baseline {model}"] = summarise_deliverable(rows)
    return out


def percent(part: int, whole: int) -> str:
    return f"{part}/{whole} ({100 * part / whole:.0f}%)" if whole else "–"


def detection_table(results: dict) -> str:
    lines = ["| Series | Defects detected by the pipeline | False alarms | Deferred proofs | Success signal |",
             "|---|---|---|---|---|"]
    for name, d in results["detection"].items():
        lines.append(f"| {name} | {d['detected']} of {d['defects']} | {d['false_alarms']} of {d['correct']} | "
                     f"{d['deferred']} | {percent(d['signal_correct'], d['signal'])} |")
    return "\n".join(lines) + "\n"


def series_table(results: dict) -> str:
    lines = ["| Series | Runs | Structural PASS | Pipeline exit 0 | Functional pass / checked | "
             "Spread of structural pass rate across reps | USD | USD/test |", "|---|---|---|---|---|---|---|---|"]
    for name, s in results["series"].items():
        rates = s["per_rep_structural_rate"]
        lines.append(f"| {name} | {s['runs']} | {percent(s['structural_pass'], s['runs'])} | "
                     f"{percent(s['pipeline_exit0'], s['runs'])} | {percent(s['functional_pass'], s['functional_checked'])} | "
                     f"{min(rates):.2f}–{max(rates):.2f} (sd {statistics.pstdev(rates):.2f}) | "
                     f"{s['usd']:.2f} | {s['usd'] / s['runs']:.3f} |")
    return "\n".join(lines) + "\n"
