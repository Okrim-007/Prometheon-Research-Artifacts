"""Sensitivity analysis: one disputed TEST-12 verdict (recorded: fail) counted as a pass.
Two causes, see README.md: equal refresh tokens within one second (program); only `revoke` is tried, not `logout` (oracle).
Recomputes every aggregate twice with the standalone instruments: as recorded, and with one row changed in a temporary overlay.
The recorded files are only read. Usage: python sensitivity.py <output directory> -> SENSITIVITY.json, facts_alternative.ergo"""
import json, sys, tempfile
from pathlib import Path

OUT = Path(sys.argv[1])
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "standalone"))
from prometheon_eval import analysis, stats, verdict_facts  # noqa: E402
from prometheon_eval.evidence import Evidence  # noqa: E402

RUNS = ROOT / "evidence/runs"
LABEL, REP, TEST = "sonnet_official_x5_freeze4", 2, "TEST-12"
rows = json.loads((RUNS / LABEL / "security_functional.json").read_text(encoding="utf-8"))
row = [r for r in rows if (r["rep"], r["test_id"]) == (REP, TEST)]
assert len(row) == 1 and row[0]["functional"] == "fail"
row[0].update(functional="pass", detail="issue=True, access=True, rotation=True, reuse_rejected=True, revocation=True")


def flat(x, p=""):
    if isinstance(x, dict):
        return {k2: v2 for k, v in x.items() for k2, v2 in flat(v, f"{p}/{k}").items()}
    if isinstance(x, list):
        return {k2: v2 for i, v in enumerate(x) for k2, v2 in flat(v, f"{p}/{i}").items()}
    return {p: x}


def compute(overlay):
    ev = Evidence(str(RUNS), overlay)
    results = analysis.analyse(ev)
    values = stats.counts(results)
    facts = verdict_facts.collect(ev)
    return {"results": flat(results), "wilson": stats.wilson_lines(values), "holm14": stats.holm_lines(stats.FAMILY_14, values),
            "holm18": stats.holm_lines(stats.FAMILY_18, values), "detection": analysis.detection_table(results).splitlines(),
            "facts": verdict_facts.to_ergo(facts)}


with tempfile.TemporaryDirectory() as t:
    (Path(t) / LABEL).mkdir()
    (Path(t) / LABEL / "security_functional.json").write_text(json.dumps(rows), encoding="utf-8")
    a, b = compute(None), compute(t)
out = {"changed_row": f"{LABEL}/rep02/{TEST}", "recorded": "fail", "alternative": "pass",
       "results_fields": {k: [a["results"].get(k), b["results"].get(k)] for k in a["results"] if a["results"].get(k) != b["results"].get(k)}}
for k in ("wilson", "detection"):
    out[k] = [[x, y] for x, y in zip(a[k], b[k], strict=True) if x != y]
for k in ("holm14", "holm18"):
    out[k] = {"recorded": a[k], "alternative": b[k]}
out["facts"] = [[x, y] for x, y in zip(a["facts"].splitlines(), b["facts"].splitlines(), strict=True) if x != y]
OUT.mkdir(parents=True, exist_ok=True)
(OUT / "SENSITIVITY.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
(OUT / "facts_alternative.ergo").write_text(b["facts"], encoding="utf-8", newline="\n")
print(json.dumps(out, indent=1, ensure_ascii=False))
