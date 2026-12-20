"""Check the integrity of this repository. Python 3.11, standard library only; reads files, executes none.

1. every file against MANIFEST.sha256, and no file without an entry;
2. the SHA-256 manifests inside the archived runs; links to redacted files are counted separately;
3. redacted frame requests: markers agree with redaction/PROMPT_TEMPLATES.csv, the rendered prompt is exactly its
   parts, and one template has one tag;
4. the logs of the check for undefined answers against the digests and the number of answers marked undefined.
Exit code 0 if nothing unexpected is found.
"""
import csv
import hashlib
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
if os.name == "nt":  # long paths
    ROOT = Path("\\\\?\\" + str(ROOT))
bad = []


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def table(name):
    with open(ROOT / "redaction" / name, encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


listed = {}
for line in (ROOT / "MANIFEST.sha256").read_text(encoding="utf-8").splitlines():
    digest, name = line.split(" *", 1)
    listed[name] = digest
present = {p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*")
           if p.is_file() and not {".git", "__pycache__", ".ergo_aux_files", "out"} & set(p.relative_to(ROOT).parts)} - {"MANIFEST.sha256"}
bad += [f"not listed: {n}" for n in sorted(present - set(listed))] + [f"missing: {n}" for n in sorted(set(listed) - present)]
actual = {n: sha(ROOT / n) for n in sorted(present)}
bad += [f"digest differs: {n}" for n in sorted(present & set(listed)) if actual[n] != listed[n]]
print(f"1. files: {len(present)} present, {sum(actual[n] == listed.get(n) for n in present)} match the manifest")

redacted = {r["file"] for name in ("GIT_STATUS_REDACTIONS.csv", "LOCAL_PATH_REDACTIONS.csv", "PROJECT_NAME_REDACTIONS.csv") for r in table(name)} | {"evidence/" + r["derivative"] for r in table("DERIVATIVES.csv")}
links = {"match": 0, "redacted": 0, "omitted": 0}
for name in sorted(n for n in present if n.startswith("evidence/runs/") and n.endswith("manifest.json") and "/generated_app/" not in n):
    content = json.loads((ROOT / name).read_text(encoding="utf-8"))
    folder = name.rsplit("/", 1)[0]
    for entry in content.get("files", []):
        # some manifests name the original working directory; the archive keeps the file beside the manifest
        target = next((t for t in (f"{folder}/{entry['path']}", f"{folder}/{entry['path'].replace(chr(92), '/').rsplit('/', 1)[-1]}") if t in present), None)
        if target is None:
            links["omitted"] += 1
            bad.append(f"manifest target not found: {name} -> {entry['path']}")
        elif actual[target] == entry["sha256"]:
            links["match"] += 1
        elif target in redacted:
            links["redacted"] += 1
        else:
            bad.append(f"chain link broken: {name} -> {target}")
print(f"2. chain links: {links['match']} match, {links['redacted']} end in a redacted file")

templates = {r["template_id"]: r for r in table("PROMPT_TEMPLATES.csv")}
requests = 0
for row in table("PROMPT_REDACTIONS.csv"):
    action = json.loads((ROOT / "evidence" / row["file"]).read_text(encoding="utf-8"))
    rendered, action = action["rendered_prompt"], action["action"]
    spec, text = action["prompt_specification"], {}
    for field in ("system_instruction", "task_description", "output_specification"):
        m = spec[field]
        record = templates[m["template_id"]]
        if (m["field"], m["commitment"], str(m["chars"])) != (field, record["commitment"], record["chars"]) \
                or action["prompt_template"] not in record["prompt_templates"].split(";"):
            bad.append(f"template record differs: {row['file']} {field}")
        text[field] = (f"[REDACTED field={field} template_id={m['template_id']} commitment={m['commitment']} "
                       f"chars={m['chars']} utf8_bytes={m['utf8_bytes']}]")
    if rendered != (f"PROMPT TEMPLATE: {action['prompt_template']}\n\nSYSTEM INSTRUCTION\n{text['system_instruction']}\n\n"
                    f"TASK DESCRIPTION\n{text['task_description']}\n\nARTIFACT CONTEXT\n{spec['artifact_context']}\n\n"
                    f"OUTPUT SPECIFICATION\n{text['output_specification']}"):
        bad.append(f"rendered prompt is not its parts: {row['file']}")
    requests += 1
if len({r["commitment"] for r in templates.values()}) != len(templates):
    bad.append("two templates share a tag")
print(f"3. redacted requests: {requests} agree with {len(templates)} template records")

wfs = ROOT / "results/wfs_check"
configs = json.loads((wfs / "WFS_RESULTS.json").read_text(encoding="utf-8"))["configs"]
for name, c in configs.items():
    if sha(wfs / c["raw_log"]) != c["public_raw_sha256"]:
        bad.append(f"log digest differs: {name}")
totals = {}
for control in (True, False):
    q = [x for n, c in configs.items() if n.startswith("control_") == control for x in c["queries"]]
    totals[control] = len(q), sum(x["solutions"] for x in q), sum(x["undefined"] for x in q)
if totals[False] != (58, 4804, 0) or totals[True][2] != 3:
    bad.append(f"undefined answers: {totals}")
print(f"4. undefined answers: {len(configs)} logs; {totals[False][0]} queries, {totals[False][1]} answers, {totals[False][2]} undefined; controls: {totals[True][2]} undefined, as intended")

for line in bad[:50]:
    print("PROBLEM", line)
print("OK" if not bad else f"{len(bad)} problems")
sys.exit(1 if bad else 0)
