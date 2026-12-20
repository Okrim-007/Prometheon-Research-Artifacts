"""Name defects in the delivered programs: a static census over the archive. Contract C7.

The names that the code of every delivered program uses are checked against the names that exist:
  local      an import of a module of the same delivery that does not exist, or of a name that the module does not
             define; an attribute of an imported local module that it does not define
  cross-file a name used without import, defined in another file of the delivery
  stdlib     an import of a standard-library module or name that does not exist (running interpreter; use 3.11)
  external   an import of a name that the installed library does not have; judged only where --envs holds a
             virtual environment with that library, otherwise not judged
  undefined  a global name that a module neither defines, imports nor finds among the builtins
  syntax     a file that does not parse
The census is a lower bound: attributes of objects and names built at run time are not checked.

Usage: python -m prometheon_eval.name_defects --runs <evidence root> --out <directory> [--envs <directory>]
"""
from __future__ import annotations

import argparse
import ast
import builtins
import importlib
import importlib.util
import json
import subprocess
import symtable
import sys
from collections import Counter, defaultdict
from pathlib import Path

from . import catalogue
from .sandbox_env import system_environment

SERIES = {
    **catalogue.PIPELINE,
    "TEST-4 ablation": list(catalogue.ABLATION.values()),
    **{f"Baseline {m}": [catalogue.BASELINE[m]] for m in ("GPT-4.1-mini", "Claude Sonnet 4.5", "Claude Haiku 4.5")},
}
BUILTINS = set(dir(builtins)) | {"__file__", "__name__", "__doc__", "__spec__", "__package__", "__loader__",
                                 "__builtins__", "__path__", "__annotations__", "__dict__", "__class__"}
STDLIB = set(sys.stdlib_module_names)
STDLIB_HOMES = ("datetime", "pathlib", "typing", "os", "sys", "json", "time", "re", "collections", "dataclasses",
                "enum", "decimal", "uuid", "hashlib", "csv", "sqlite3", "logging", "math", "random", "functools")


# ---------------------------------------------------------------- local modules of one delivery
class App:
    def __init__(self, root: Path):
        self.root = root
        self.files = [p for p in root.rglob("*.py") if "__pycache__" not in p.parts]
        self.trees: dict[Path, ast.Module] = {}
        self.broken: list[Path] = []
        for p in self.files:
            try:
                self.trees[p] = ast.parse(p.read_text(encoding="utf-8", errors="replace"), str(p))
            except SyntaxError:
                self.broken.append(p)
        # every directory that can be on sys.path: the delivery root and the directory of each file
        self.roots = {root} | {p.parent for p in self.files}

    def module_file(self, dotted: str, base: Path | None = None) -> Path | None | bool:
        """The file of a local module, True for a local package directory without __init__, None if absent."""
        for r in ([base] if base else sorted(self.roots, key=lambda x: len(x.parts))):
            p = r.joinpath(*dotted.split("."))
            if p.with_suffix(".py").is_file():
                return p.with_suffix(".py")
            if (p / "__init__.py").is_file():
                return p / "__init__.py"
            if p.is_dir() and any(p.glob("*.py")):
                return True
        return None

    def is_local_top(self, top: str) -> bool:
        return any((r / f"{top}.py").is_file() or (r / top).is_dir() and any((r / top).rglob("*.py"))
                   for r in self.roots)


def defined_names(tree: ast.Module) -> tuple[set[str], bool]:
    """Top-level names a module defines; True if it uses a star import or __getattr__ (then unknown)."""
    names, open_ = set(), False
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)) and node in tree.body:
            names.add(node.name)
            if node.name == "__getattr__":
                open_ = True
    for node in tree.body:
        for n in ast.walk(node):
            if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Store):
                names.add(n.id)
            elif isinstance(n, (ast.Import, ast.ImportFrom)):
                for a in n.names:
                    if a.name == "*":
                        open_ = True
                    names.add((a.asname or a.name).split(".")[0])
            elif isinstance(n, ast.Global):
                names.update(n.names)
            elif isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                names.add(n.name)
    return names, open_


# ---------------------------------------------------------------- external libraries (built environments)
def env_index(envs: Path | None) -> dict[str, Path]:
    idx = {}
    for env in sorted(envs.iterdir()) if envs and envs.exists() else []:
        sp, py = env / "Lib" / "site-packages", env / "Scripts" / "python.exe"
        if not (sp.is_dir() and py.is_file()):
            continue
        for p in sp.iterdir():
            name = p.stem if p.suffix in (".py", ".pyd") else p.name
            if p.is_dir() and ((p / "__init__.py").exists() or any(p.glob("*.py"))) or p.suffix in (".py", ".pyd"):
                idx.setdefault(name.split(".")[0], py)
    return idx


def check_external(py: Path, items: list[tuple[str, str | None]]) -> dict:
    code = ("import importlib,json,sys\nres={}\n"
            "for m,n in json.loads(sys.argv[1]):\n"
            "  k=m+':'+(n or '')\n"
            "  try:\n"
            "    mod=importlib.import_module(m)\n"
            "    if n and not hasattr(mod,n):\n"
            "      try: importlib.import_module(m+'.'+n)\n"
            "      except Exception: res[k]='missing name'; continue\n"
            "    res[k]='ok'\n"
            "  except ModuleNotFoundError as e: res[k]='missing module: '+str(e.name)\n"
            "  except Exception as e: res[k]='ok (import raised '+type(e).__name__+')'\n"
            "print(json.dumps(res))\n")
    out = subprocess.run([str(py), "-c", code, json.dumps(items)], capture_output=True, text=True, timeout=600, env=system_environment())
    return json.loads(out.stdout.strip().splitlines()[-1]) if out.stdout.strip() else {}


def stdlib_has(mod: str, name: str | None) -> bool:
    try:
        if importlib.util.find_spec(mod) is None:
            return False
    except (ModuleNotFoundError, ValueError):
        return False
    if not name:
        return True
    try:
        m = importlib.import_module(mod)
    except Exception:
        return True  # platform-specific module: not judged
    if hasattr(m, name):
        return True
    try:
        return importlib.util.find_spec(f"{mod}.{name}") is not None
    except (ModuleNotFoundError, ValueError):
        return False


# ---------------------------------------------------------------- census of one delivery
def census(app: App, ext_queue: list) -> list[dict]:
    found = []
    defs = {p: defined_names(t) for p, t in app.trees.items()}

    def local_defs(f):
        return defs.get(f, (set(), True)) if isinstance(f, Path) else (set(), True)

    for p, tree in app.trees.items():
        rel = str(p.relative_to(app.root))
        local_aliases: dict[str, Path] = {}
        for node in ast.walk(tree):
            if isinstance(node, ast.ImportFrom):
                if node.level:
                    base = p.parent
                    for _ in range(node.level - 1):
                        base = base.parent
                    target = app.module_file(node.module, base) if node.module else (base / "__init__.py"
                                                                                       if (base / "__init__.py").exists() else True)
                    if target is None:
                        found.append(dict(kind="local", file=rel, name=f"{'.' * node.level}{node.module}", what="no such module"))
                        continue
                    names, open_ = local_defs(target)
                    for a in node.names:
                        if a.name != "*" and not open_ and a.name not in names and not app.module_file(
                                a.name, target.parent if isinstance(target, Path) else base):
                            found.append(dict(kind="local", file=rel, name=f"{node.module}.{a.name}", what="name not defined"))
                    continue
                mod = node.module or ""
                top = mod.split(".")[0]
                if app.is_local_top(top):
                    target = app.module_file(mod)
                    if target is None:
                        found.append(dict(kind="local", file=rel, name=mod, what="no such module"))
                        continue
                    names, open_ = local_defs(target)
                    for a in node.names:
                        if a.name == "*" or open_ or a.name in names:
                            continue
                        if app.module_file(f"{mod}.{a.name}"):
                            continue
                        found.append(dict(kind="local", file=rel, name=f"{mod}.{a.name}", what="name not defined"))
                elif top in STDLIB:
                    for a in node.names:
                        if a.name != "*" and not stdlib_has(mod, a.name):
                            found.append(dict(kind="stdlib", file=rel, name=f"{mod}.{a.name}", what="no such name"))
                else:
                    for a in node.names:
                        if a.name != "*":
                            ext_queue.append((found, rel, top, mod, a.name))
            elif isinstance(node, ast.Import):
                for a in node.names:
                    top = a.name.split(".")[0]
                    if app.is_local_top(top):
                        target = app.module_file(a.name)
                        if target is None:
                            found.append(dict(kind="local", file=rel, name=a.name, what="no such module"))
                        elif isinstance(target, Path) and not a.asname and "." not in a.name or a.asname:
                            local_aliases[a.asname or a.name] = target
                    elif top in STDLIB:
                        if not stdlib_has(a.name, None):
                            found.append(dict(kind="stdlib", file=rel, name=a.name, what="no such module"))
                    else:
                        ext_queue.append((found, rel, top, a.name, None))
        # attributes of imported local modules
        for node in ast.walk(tree):
            if isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name) and node.value.id in local_aliases:
                target = local_aliases[node.value.id]
                if isinstance(target, Path):
                    names, open_ = local_defs(target)
                    if not open_ and node.attr not in names and not app.module_file(node.attr, target.parent):
                        found.append(dict(kind="local", file=rel, name=f"{node.value.id}.{node.attr}",
                                          what="attribute not defined"))
        # undefined global names
        try:
            top_table = symtable.symtable(p.read_text(encoding="utf-8", errors="replace"), str(p), "exec")
        except SyntaxError:
            continue
        mod_names, open_ = defs[p]
        if open_:
            continue
        seen = set()

        def walk(t):
            for s in t.get_symbols():
                n = s.get_name()
                if s.is_referenced() and (s.is_global() or t.get_type() == "module") and not s.is_assigned() \
                        and not s.is_imported() and n not in mod_names and n not in BUILTINS and n not in seen:
                    if t.get_type() == "module" and (s.is_local() or s.is_parameter()):
                        continue
                    seen.add(n)
                    found.append(dict(kind="undefined", file=rel, name=n, what="global name never defined"))
            for c in t.get_children():
                walk(c)
        walk(top_table)
    elsewhere = {}  # names that a file of the delivery really defines (def, class, assignment), not imports
    for f, tr in app.trees.items():
        for node in tr.body:
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                elsewhere.setdefault(node.name, f)
            elif isinstance(node, (ast.Assign, ast.AnnAssign)):
                for tg in (node.targets if isinstance(node, ast.Assign) else [node.target]):
                    for x in ast.walk(tg):
                        if isinstance(x, ast.Name):
                            elsewhere.setdefault(x.id, f)
    for d in found:
        if d["kind"] != "undefined":
            continue
        if d["name"] in elsewhere and str(elsewhere[d["name"]].relative_to(app.root)) != d["file"]:
            d["kind"], d["what"] = "cross-file", f"defined in {elsewhere[d['name']].relative_to(app.root)}, not imported"
        elif any(stdlib_has(m, d["name"]) for m in STDLIB_HOMES):
            d["what"] = "standard-library name not imported"
        else:
            d["what"] = "defined nowhere in the delivery"
    for b in app.broken:
        found.append(dict(kind="syntax", file=str(b.relative_to(app.root)), name="-", what="does not parse"))
    return found


def main() -> None:
    ap = argparse.ArgumentParser(prog="prometheon_eval.name_defects")
    ap.add_argument("--runs", required=True, type=Path)
    ap.add_argument("--out", required=True, type=Path)
    ap.add_argument("--envs", type=Path)
    args = ap.parse_args()
    envs = env_index(args.envs)
    rows, ext_queue = [], []
    for series, labels in SERIES.items():
        for label in labels:
            base = args.runs / label
            func = {}
            for fn in ("functional.json", "security_functional.json"):
                for r in json.loads((base / fn).read_text(encoding="utf-8")) if (base / fn).exists() else []:
                    func[(r["rep"], r["test_id"])] = r
            for res in sorted(base.glob("rep*/TEST-*/result.json")):
                r = json.loads(res.read_text(encoding="utf-8"))
                app_dir = res.parent / "generated_app"
                f = func.get((r["rep"], r["test_id"]), {})
                row = dict(series=series, label=label, rep=r["rep"], test=r["test_id"],
                           structural=r.get("paper_status"), functional=f.get("functional"),
                           detail=f.get("detail"), exit=(r.get("pipeline") or {}).get("pipeline_exit"),
                           files=0, defects=[])
                if app_dir.is_dir():
                    app = App(app_dir)
                    row["files"] = len(app.files)
                    row["defects"] = census(app, ext_queue)
                rows.append(row)
    # external names, checked in the built environments, batched per environment
    per_env: dict[Path, set] = defaultdict(set)
    for found, rel, top, mod, name in ext_queue:
        if top in envs:
            per_env[envs[top]].add((mod, name))
    results = {}
    for py, items in per_env.items():
        results[py] = check_external(py, sorted(items, key=lambda x: (x[0], x[1] or "")))
    for found, rel, top, mod, name in ext_queue:
        if top not in envs:
            continue  # no environment was built for this program (test without a functional check): not judged
        v = results[envs[top]].get(f"{mod}:{name or ''}", "ok")
        if v.startswith("missing"):
            found.append(dict(kind="external", file=rel, name=f"{mod}.{name}" if name else mod, what=v))
    # deduplicate per run
    for row in rows:
        uniq = {(d["kind"], d["file"], d["name"], d["what"]): d for d in row["defects"]}
        row["defects"] = list(uniq.values())
    write(rows, args.out)


def write(rows: list[dict], out: Path) -> None:
    out.mkdir(parents=True, exist_ok=True)
    (out / "name_defects.json").write_text(json.dumps(rows, indent=1), encoding="utf-8")
    md = ["# Name defects in the delivered programs", "",
          f"Static census over the archived deliveries of the {len(rows)} evaluation runs. "
          "A run counts once per kind. Lower bound: attributes of objects and names built at run time are not checked.", "",
          "| Series | Runs | Delivered | Mean files | Any name defect | cross-file | local import | stdlib | external | undefined | syntax |",
          "|---|---|---|---|---|---|---|---|---|---|---|"]
    by = defaultdict(list)
    for r in rows:
        by[r["series"]].append(r)
    for s, rs in by.items():
        d = [r for r in rs if r["files"]]
        k = lambda kind: sum(any(x["kind"] == kind for x in r["defects"]) for r in d)
        anyd = sum(bool(r["defects"]) for r in d)
        mf = sum(r["files"] for r in d) / len(d) if d else 0
        md.append(f"| {s} | {len(rs)} | {len(d)} | {mf:.1f} | {anyd} | {k('cross-file')} | {k('local')} | {k('stdlib')} | {k('external')} | "
                  f"{k('undefined')} | {k('syntax')} |")
    # outcome of runs with and without name defects (pipeline and baseline, functional checks only)
    md += ["", "## Functional outcome by presence of a name defect", "",
           "| Group | Runs checked | with name defect: pass / not pass | without: pass / not pass |", "|---|---|---|---|"]
    for grp, pred in (("Pipeline (all series and ablation)", lambda r: not r["series"].startswith("Baseline")),
                      ("Baseline", lambda r: r["series"].startswith("Baseline"))):
        rs = [r for r in rows if pred(r) and r["functional"] in ("pass", "fail", "not_runnable")]
        w = [r for r in rs if r["defects"]]
        wo = [r for r in rs if not r["defects"]]
        ok = lambda xs: sum(r["functional"] == "pass" for r in xs)
        md.append(f"| {grp} | {len(rs)} | {ok(w)} / {len(w) - ok(w)} | {ok(wo)} / {len(wo) - ok(wo)} |")
    md += ["", "## Every defect", "", "| Series | Run | Kind | File | Name | What | Functional |", "|---|---|---|---|---|---|---|"]
    for r in rows:
        for x in r["defects"]:
            md.append(f"| {r['series']} | rep{r['rep']:02d}/{r['test']} | {x['kind']} | `{x['file']}` | `{x['name']}` | "
                      f"{x['what']} | {r['functional'] or '–'} |")
    (out / "name_defects.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print("\n".join(md[:20]))


if __name__ == "__main__":
    main()
