"""python -m prometheon_eval <command> --runs <evidence root> [--overlay <derivatives>] --out <directory>

  analysis   results.json, series_table.md, detection_table.md, statistics.txt
  facts      verdict_facts.json, prometheon_verdict_facts.ergo
  delivery   delivery.json (dependencies and completion of every delivery)
  gate       gate.json (needs --kb and ErgoAI)
  structural structural.json (needs --suite; verdicts from the recorded execution, nothing is executed)
"""
import argparse
import json
import sys
from pathlib import Path

from . import analysis, catalogue, environment, gate_replay, stats, structural, verdict_facts
from .evidence import Evidence


def main() -> int:
    ap = argparse.ArgumentParser(prog="prometheon_eval", description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("command", choices=["analysis", "facts", "delivery", "gate", "structural"])
    ap.add_argument("--runs", required=True)
    ap.add_argument("--overlay")
    ap.add_argument("--out", required=True)
    ap.add_argument("--kb", help="directory with the gate knowledge base")
    ap.add_argument("--suite", help="test suite file (structural criteria)")
    args = ap.parse_args()
    if args.command == "gate" and not args.kb:
        ap.error("gate needs --kb")
    if args.command == "structural" and not args.suite:
        ap.error("structural needs --suite")
    ev, out = Evidence(args.runs, args.overlay), Path(args.out)
    out.mkdir(parents=True, exist_ok=True)

    def write(name, content):
        text = content if isinstance(content, str) else json.dumps(content, indent=1, ensure_ascii=False) + "\n"
        (out / name).write_text(text, encoding="utf-8", newline="\n")

    if args.command == "analysis":
        results = analysis.analyse(ev)
        values = stats.counts(results)
        write("results.json", results)
        write("series_table.md", analysis.series_table(results))
        write("detection_table.md", analysis.detection_table(results))
        write("statistics.txt", "\n".join(
            ["# Wilson 95% intervals", *stats.wilson_lines(values), "", "# Holm, 14 tests",
             *stats.holm_lines(stats.FAMILY_14, values), "", "# Holm, 18 tests",
             *stats.holm_lines(stats.FAMILY_18, values)]) + "\n")
    elif args.command == "facts":
        rows = verdict_facts.collect(ev)
        write("verdict_facts.json", rows)
        write("prometheon_verdict_facts.ergo", verdict_facts.to_ergo(rows))
    elif args.command == "delivery":
        rows = []
        for label in catalogue.all_labels():
            for run_dir in ev.run_dirs(label):
                app = run_dir / "generated_app"
                if app.is_dir():
                    fragment = ev.fragment(run_dir)
                    rows.append({"run": f"{label}/{run_dir.parent.name}/{run_dir.name}",
                                 **environment.completion(app, fragment), "verdict": environment.deliverable(app, fragment)})
        write("delivery.json", rows)
    elif args.command == "structural":
        suite = {t["test_id"]: t for t in json.loads(Path(args.suite).read_text(encoding="utf-8"))["tests"]}
        rows = []
        for label in catalogue.all_labels():
            for run_dir in ev.run_dirs(label):
                r, app = ev.json(run_dir / "result.json"), run_dir / "generated_app"
                verdict, reason = structural.judge(suite[r["test_id"]], app, r["paper_evidence"]["execution"].get("app"), r["file_count"])
                rows.append({"run": f"{label}/{run_dir.parent.name}/{run_dir.name}", "verdict": verdict, "reason": reason,
                             "recorded": r["paper_status"], "files_now": structural.count_files(app), "files_recorded": r["file_count"]})
        write("structural.json", rows)
        print(f"{sum(x['verdict'] == x['recorded'] for x in rows)} of {len(rows)} verdicts equal the recorded ones")
    else:
        plans, runs = [], {}
        for label in [*catalogue.pipeline_labels(), *catalogue.ABLATION.values()]:
            for run_dir in ev.run_dirs(label):
                plan = gate_replay.initial_plan(ev, run_dir)
                if plan is not None and plan not in plans:
                    plans.append(plan)
                runs[f"{label}/{run_dir.parent.name}/{run_dir.name}"] = None if plan is None else plans.index(plan) + 1
        write("gate.json", {"runs": runs, "plans": plans, "results": [gate_replay.run_gate(p, Path(args.kb)) for p in plans]})
    return 0


if __name__ == "__main__":
    sys.exit(main())
