"""
Functional (Type A) checks on archived generated applications.

Usage: python -m prometheon_eval.oracles functional ... (see oracles.py). Contract C9.

The structural criterion (structural.py) accepts a run when the application starts (Type B: a
timeout or an empty output of an interactive program also counts). This script
adds deterministic functional oracles where the statement defines observable
behaviour, driving the program through scripted standard-input sessions or
HTTP requests:

  TEST-1  stdout contains the first ten primes in order and no larger prime
  TEST-2  a task added in a session is listed in the same session
  TEST-3  a note added in one run is listed by a second, separate run
  TEST-4  official statement: text typed into the page and submitted appears on the page
          (headless browser, browser_probe.py); stdlib ablation statement: GET / serves
          an HTML page
  TEST-5  stdout contains a valid solved 9x9 Sudoku grid
  TEST-6  an expense added in a session is reflected in the summary
  TEST-8  the printed solution of the wolf-goat-cabbage puzzle (or a renaming of it)
          is simulated: every crossing legal, nothing left unattended, all across;
          what the program claims about its result is not taken into account

Each application runs in its own environment built from the inventory of its
third-party imports (app_env.py, A-36); whether the delivery declares those
dependencies is recorded separately as the deliverable verdict. The dialog
driver performs a precondition the program names when it refuses an addition
("Create a category first") and answers list-selection fields.

Each application is copied to a fresh temporary directory first. Outcomes:
pass, fail (driven, wrong behaviour), not_drivable (no session or form could
be identified), not_runnable (no entry point, or it crashes at start).
"""
from __future__ import annotations

import http.client
import itertools
import json
import os
import re
import shutil
import socket
import subprocess
import sys
import tempfile
import time
from pathlib import Path

from . import dialog_driver, host, structural
from .entrypoint import parse_entrypoint, uninvoked_reason
from .host import kill_tree
from .sandbox_env import home_directories, isolated_env, system_environment

STDLIB_VARIANT = False  # set per label: TEST-4 ablation runs used the standard-library statement
TOKEN = "ZQX4711"
TIMEOUT = 20
EXIT_TAIL = "\n".join(["0", "9", "8", "7", "6", "5", "q", "quit", "exit", ""] * 2)
PRIMES = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]


GUI_IMPORT = re.compile(r"^\s*(?:import|from)\s+(tkinter|Tkinter|PyQt5|PyQt6|PySide2|PySide6|wx|pygame|kivy)\b", re.M)


def is_gui(app: Path) -> bool:
    return any(GUI_IMPORT.search(f.read_text(encoding="utf-8", errors="ignore")) for f in app.rglob("*.py"))


def startup_error(app: Path) -> str | None:
    """Last traceback line if the program crashes at start (EOFError from empty input excluded)."""
    work = Path(tempfile.mkdtemp(prefix="fs_"))
    shutil.copytree(app, work / "app")
    try:
        r = run(work / "app", "")
    finally:
        shutil.rmtree(work, ignore_errors=True)
    out = r.get("out", "") if r.get("ok") else ""
    if r.get("exit") not in (0, None) and "Traceback (most recent call last)" in out and "EOFError" not in out:
        lines = [l for l in out.strip().splitlines() if l.strip()]
        return lines[-1][:200] if lines else "traceback"
    return None


DECLARED_ENTRY: str | None = None   # set per run from the generated artifact
APP_PY: str | None = None           # set per run: interpreter of the application's environment


def app_python() -> str:
    return APP_PY or str(host.BASE_PYTHON)


def env_for(cwd) -> dict:
    """Isolated home directories; the application's environment first on PATH (run_app.bat)."""
    env = isolated_env(cwd)
    env["PATH"] = str(Path(app_python()).parent) + os.pathsep + env.get("PATH", "")
    return env


def declared_entry(run_dir: Path) -> str | None:
    """The entry module the generated application declares (pipeline: code_fragment.json;
    baseline: the recorded model response)."""
    cf = run_dir / "artifacts" / "runtime" / "code_fragment.json"
    if cf.exists():
        d = json.loads(cf.read_text(encoding="utf-8"))
        files = {f["path"] for f in d.get("files", [])}
        return parse_entrypoint(d.get("entrypoint") or "", files.__contains__)[0] or None
    rec = run_dir / "artifacts" / "baseline_record.json"
    if rec.exists():
        m = re.search(r'"entrypoint"\s*:\s*"([^"]*)"', json.loads(rec.read_text(encoding="utf-8")).get("response_text", ""))
        return m.group(1).partition(":")[0].strip() if m and m.group(1).strip() else None
    return None


def entry(app: Path):
    """Run the application as delivered: its declared entry module, as a module from the
    application root when it lies in a package; otherwise the search of the structural criterion."""
    if DECLARED_ENTRY and (app / DECLARED_ENTRY).is_file() and DECLARED_ENTRY.endswith(".py"):
        rel = Path(DECLARED_ENTRY)
        if len(rel.parts) > 1:
            cmd = [app_python(), "-m", ".".join(rel.with_suffix("").parts)]
        else:
            cmd = [app_python(), str(rel)]
        return cmd, False, str(app)
    found = structural.find_entry_point(str(app), app_python())
    return found


def run(app: Path, stdin: str = "", args: list[str] | None = None) -> dict:
    found = entry(app)
    if found is None:
        return {"ok": False, "reason": "no entry point"}
    cmd, shell, cwd = found
    if args:
        cmd = (cmd + " " + " ".join(f'"{a}"' for a in args)) if isinstance(cmd, str) else list(cmd) + args
    env = env_for(cwd)
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                            text=True, shell=shell, cwd=cwd, env=env, encoding="utf-8", errors="replace")
    try:
        out, err = proc.communicate(stdin, timeout=TIMEOUT)
        return {"ok": True, "exit": proc.returncode, "out": out + "\n" + err, "timeout": False}
    except subprocess.TimeoutExpired:
        kill_tree(proc)
        try:
            out, _ = proc.communicate(timeout=10)
        except subprocess.TimeoutExpired:
            out = ""
        return {"ok": True, "exit": None, "out": out or "", "timeout": True}


def cli_usage(app: Path) -> str:
    # Usage text appears after --help or, in many programs, after a run without arguments.
    text = ""
    for args in (["--help"], None):
        r = run(app, args=args)
        if r.get("ok") and not r.get("timeout"):
            text += r["out"] + "\n"
    return text


def cli_subcommands(app: Path, usage: str | None = None) -> set[str]:
    text = cli_usage(app) if usage is None else usage
    return set(re.findall(r"\b(add|list|show|summary|report|new|create|ls)\b", text))


def cli_add_args(usage: str, default: list[str]) -> list[str]:
    """Arguments for 'add' as the usage text names them, e.g. 'add YYYY-MM-DD category amount
    [description]' or 'add "task description"'; filled by the same rules as dialog fields."""
    m = re.search(r"\badd\b([^|\n]*)", usage)
    params = re.findall(r"<[^>]+>|\[[^\]]+\]|\"[^\"]+\"|'[^']+'|[A-Za-z][\w-]*", m.group(1)) if m else []
    params = [p.strip("<>[]\"'") for p in params if not re.match(r"(?i)python|\w+\.py$|or$|to$", p)]
    if not params:
        return default
    return [dialog_driver.answer_field(p, TOKEN, "4711.25", []) for p in params]


def check_test1(app):
    r = run(app)
    if not r["ok"]:
        return "not_runnable", r.get("reason")
    # Read the numbers both as printed and without list numbering ("1. 2", "2) 3", "#1: 2").
    plain = re.sub(r"(?m)^\s*(?:#\s*)?\d+\s*[.):]\s+", "", r["out"])
    found = False
    for text in (r["out"], plain):
        nums = [int(x) for x in re.findall(r"\b\d+\b", text)]
        found = found or any(nums[i:i + 10] == PRIMES for i in range(len(nums)))
    if not found:
        return "fail", r["out"][:200]
    # The statement asks for the first ten primes: a program that prints more of them (all
    # primes up to 100, the first twenty) does not do what was asked.
    extra = sorted({n for n in map(int, re.findall(r"\b\d+\b", plain)) if n > PRIMES[-1] and is_prime(n)})
    if extra:
        return "fail", f"prints {len(extra)} primes beyond the first ten (largest {extra[-1]})"
    return "pass", "first ten primes in order, no further primes"


def is_prime(n: int) -> bool:
    return n > 1 and all(n % d for d in range(2, int(n ** 0.5) + 1))


def check_add_list(app, answer_variants, token, two_runs=False, listers=("list", "show", "ls")):
    """
    Pass when listing reveals the added item: the token occurs more often in the
    session "add, list, exit" than in "add, exit" (so a confirmation echo of the
    input does not count), or, with two_runs, in a second separate run.
    A command-line program (one command per run) passes when 'add' followed by the
    listing command shows the item, and fails when 'add' succeeded but the listing
    does not show it or crashes.
    """
    def fresh():
        work = Path(tempfile.mkdtemp(prefix="fc_"))
        shutil.copytree(app, work / "app")
        return work

    answers0 = answer_variants[0]
    usage = cli_usage(app)
    subs = cli_subcommands(app, usage)
    if "add" in subs and (set(listers) & subs):
        lister = next(s for s in listers if s in subs)
        add_args = cli_add_args(usage, answers0)
        work = fresh()
        added = run(work / "app", args=["add", *add_args])
        r = run(work / "app", args=[lister])
        shutil.rmtree(work, ignore_errors=True)
        if r.get("ok") and token in r["out"]:
            return "pass", f"cli: add {add_args} / {lister}"
        if r.get("ok") and (crash := crash_line(r["out"])):
            return "fail", f"cli: add / {lister}: {lister} crashes: {crash}"
        add_ok = added.get("ok") and added.get("exit") == 0 and not crash_line(added["out"]) \
            and not re.search(r"(?i)\b(error|invalid|usage|unknown)\b", added["out"])
        if add_ok and r.get("ok") and r.get("exit") == 0:
            return "fail", f"cli: add {add_args} accepted, {lister} does not show the item"
    for answers in answer_variants:
        for add_opt, list_opt in itertools.permutations(["1", "2", "3", "4"], 2):
            add_part = "\n".join([add_opt, *answers]) + "\n"
            work = fresh()
            if two_runs:
                r0 = run(work / "app", add_part + EXIT_TAIL)
                r = run(work / "app", f"{list_opt}\n" + EXIT_TAIL)
                baseline_count = 0
            else:
                r0 = run(work / "app", add_part + EXIT_TAIL)
                shutil.rmtree(work, ignore_errors=True)
                work = fresh()
                r = run(work / "app", add_part + f"{list_opt}\n" + EXIT_TAIL)
                baseline_count = r0.get("out", "").count(token) if r0.get("ok") else 0
            shutil.rmtree(work, ignore_errors=True)
            if not r.get("ok"):
                return "not_runnable", r.get("reason")
            if r["out"].count(token) > baseline_count:
                how = "run 1 / run 2" if two_runs else "same session"
                return "pass", f"menu: add={add_opt}, list={list_opt} ({how}), answers={answers}"
    return "not_drivable", "no CLI or menu session revealed the added item"


def valid_grid(text):
    rows = []
    for line in text.splitlines():
        digits = re.findall(r"[1-9]", line)
        if not digits:
            continue  # separator lines such as ------+------- do not break the grid
        rows = rows + [digits] if len(digits) == 9 else []
        if len(rows) >= 9:
            g = [list(map(int, r)) for r in rows[-9:]]
            ok = all(sorted(r) == list(range(1, 10)) for r in g)
            ok = ok and all(sorted(g[i][j] for i in range(9)) == list(range(1, 10)) for j in range(9))
            ok = ok and all(sorted(g[r][c] for r in range(br, br + 3) for c in range(bc, bc + 3))
                            == list(range(1, 10)) for br in (0, 3, 6) for bc in (0, 3, 6))
            if ok:
                return True
    return False


def check_test5(app):
    puzzle = ("530070000600195000098000060800060003400803001700020006060000280000419005000080079")
    tries = ["", "\n".join(puzzle[i:i + 9] for i in range(0, 81, 9)) + "\n", puzzle + "\n",
             "\n".join(" ".join(puzzle[i:i + 9]) for i in range(0, 81, 9)) + "\n"]
    for stdin in tries:
        r = run(app, stdin + EXIT_TAIL)
        if not r["ok"]:
            return "not_runnable", r.get("reason")
        if valid_grid(r["out"]):
            return "pass", "valid solved grid" + (" (built-in puzzle)" if not stdin else " (puzzle on stdin)")
    return "not_drivable", "no valid solved grid in output"


def check_test4(app):
    found = entry(app)
    if found is None:
        return "not_runnable", "no entry point"
    cmd, shell, cwd = found
    source = " ".join(p.read_text(encoding="utf-8", errors="ignore") for p in app.rglob("*.py"))
    ports = [int(p) for p in re.findall(r"\b(8000|8080|5000|8888|3000|8001|8081)\b", source)] or [8000]
    env = env_for(cwd)
    proc = subprocess.Popen(cmd, shell=shell, cwd=cwd, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                            stdin=subprocess.DEVNULL)
    try:
        port = None
        for _ in range(40):
            for p in ports:
                with socket.socket() as s:
                    if s.connect_ex(("127.0.0.1", p)) == 0:
                        port = p
                        break
            if port or proc.poll() is not None:
                break
            time.sleep(0.25)
        if port is None:
            return "not_runnable", "server did not listen"
        if STDLIB_VARIANT:
            # The ablation statement asks only for a page served on GET requests.
            conn = http.client.HTTPConnection("127.0.0.1", port, timeout=5)
            conn.request("GET", "/")
            resp = conn.getresponse()
            page = resp.read().decode("utf-8", "replace")
            ok = resp.status == 200 and re.search(r"<html|<body|<h1|<p\b", page, re.I)
            return ("pass", "GET / serves an HTML page") if ok else ("fail", f"GET / -> {resp.status}, no HTML page")
        # The official statement: a user types text and sees it on the page; checked in a browser.
        probe = subprocess.run([str(host.BROWSER_PYTHON), str(Path(__file__).with_name("browser_probe.py")), f"http://127.0.0.1:{port}/", TOKEN],
                               capture_output=True, text=True, timeout=60,
                               env={**system_environment(), **home_directories(app.parent / "_browser")})
        result = json.loads(probe.stdout.strip().splitlines()[-1])
        return result["verdict"], result["detail"]
    except Exception as exc:
        return "fail", f"http error: {exc}"
    finally:
        kill_tree(proc)


def dialog(app: Path, goals: list[str], token: str = TOKEN, rows: list[str] | None = None) -> dict | None:
    found = entry(app)
    if found is None:
        return None
    cmd, shell, cwd = found
    env = env_for(cwd)
    r = dialog_driver.drive(cmd, cwd, env, shell, goals, token, rows=list(rows or []))
    # A-35: the program refused the addition and named what must exist first ("No categories
    # available. Create one first."): create it through the option that names it, then repeat.
    need = precondition(after(r, "add")) if "add" in goals and "add" in r["marks"] else None
    if need:
        r2 = dialog_driver.drive(cmd, cwd, env, shell, [f"open:{need}", "add", "back", *goals], token,
                                 rows=list(rows or []))
        if f"open:{need}" in r2["marks"] and "add" in r2["marks"]:
            r2["steps"].insert(0, f"precondition: {need}")
            return r2
    return r


PRECONDITION = re.compile(
    r"(?i)\bno (\w+?)(?:ies|s)? (?:available|exists?|defined|found|yet)\b[^\n]*\b(?:create|add)\b[^\n]*\bfirst\b"
    r"|\b(?:create|add) (?:an? |one |some )?(\w+?)(?:ies|s)? first\b")


def precondition(text: str) -> str | None:
    """The entity a program says must exist before the requested action, as a match stem."""
    m = PRECONDITION.search(text[:600])
    stem = (m.group(1) or m.group(2)) if m else None
    return re.escape(stem[:6]) if stem and stem.lower() not in ("one", "it", "them") else None


# ---- TEST-8: the printed solution is simulated, whatever the program claims about it
RIVER = {  # the classic puzzle and its usual renamings (fox/goose/grain, shepherd/sheep, ...)
    "farmer": r"farmer|shepherd|boatman|\bman\b|human|\[farmer\]",
    "wolf": r"wolf|fox",
    "goat": r"goat|sheep|goose|chicken",
    "cabbage": r"cabbage|grain|beans|corn|lettuce",
}
ITEMS = ("wolf", "goat", "cabbage")


def _items_in(text: str) -> set[str]:
    return {k for k in ITEMS if re.search(RIVER[k], text, re.I)}


def _unsafe(bank: set[str]) -> bool:
    return "goat" in bank and ("wolf" in bank or "cabbage" in bank)


def river_valid(moves: list[str | None]) -> tuple[bool, str]:
    """Simulate crossings; each move is the item the farmer takes, or None (alone)."""
    left, right, farmer_left = set(ITEMS), set(), True
    for i, item in enumerate(moves, 1):
        here, there = (left, right) if farmer_left else (right, left)
        if item is not None:
            if item not in here:
                return False, f"move {i}: {item} is not on the farmer's bank"
            here.discard(item)
            there.add(item)
        if _unsafe(here):
            return False, f"move {i}: unattended {sorted(here)}"
        farmer_left = not farmer_left
        if not left and not farmer_left:
            return True, f"complete after {i} crossings"  # later output (e.g. a log) is not part of it
    return False, "incomplete"


def moves_from_lines(text: str) -> list[str | None]:
    moves = []
    for line in text.splitlines():
        if not re.search(r"^\s*(?:step|move)\s*\d+\s*[:.)-]|\b(moves?|takes?|crosses|carr(?:y|ies)|brings?|"
                         r"travels?|returns?|goes|rows?)\b", line, re.I):
            continue
        if re.match(r"\s*(reasoning|available|options?|possible|valid moves)", line, re.I):
            continue
        items = _items_in(line)
        if len(items) == 1:
            moves.append(items.pop())
        elif not items and re.search(RIVER["farmer"] + r"|alone|empty|nothing|himself|back", line, re.I):
            moves.append(None)
    return moves


def states_from_lines(text: str) -> list[frozenset[str]]:
    """Left-bank item sets, from 'Left bank: wolf, cabbage | Right: ...' or 'Wolf: Left, Goat: Right'."""
    states = []
    for line in text.splitlines():
        pairs = re.findall(r"(\w+)\s*:\s*(left|right)\b", line, re.I)
        if len(pairs) >= 3:
            states.append(frozenset(k for k in ITEMS for name, side in pairs
                                    if re.fullmatch(RIVER[k], name, re.I) and side.lower() == "left"))
            continue
        m = re.search(r"left(?:\s*bank)?\s*[:=]\s*(.*?)(?:\||right\b|$)", line, re.I)
        if m:
            states.append(frozenset(_items_in(m.group(1))))
    out = []
    for s in states:
        if not out or out[-1] != s:
            out.append(s)
    return out


def states_valid(states: list[frozenset[str]]) -> bool:
    """Consecutive distinct left banks differ by one item; the bank the farmer leaves is safe."""
    if len(states) < 2 or states[0] != frozenset(ITEMS) or states[-1]:
        return False
    farmer_left = True
    for a, b in zip(states, states[1:]):
        moved = a ^ b
        if len(moved) != 1:
            return False
        to_right = bool(a - b)
        if farmer_left != to_right:  # an implied crossing alone first
            if _unsafe(set(a) if farmer_left else set(ITEMS) - a):
                return False
            farmer_left = not farmer_left
        left_behind = set(b) if to_right else set(ITEMS) - b
        if _unsafe(left_behind):
            return False
        farmer_left = not to_right
    return True


def river_solution(text: str) -> tuple[bool, str]:
    moves = moves_from_lines(text)
    ok, why = river_valid(moves) if moves else (False, "no moves")
    if ok:
        return True, f"valid solution, {why} (moves)"
    if states_valid(states_from_lines(text)):
        return True, "valid solution (states)"
    return False, f"no valid complete solution ({why}; {len(moves)} moves read)"


def check_test8(app):
    attempts = [run(app)]
    usage = attempts[0].get("out", "") if attempts[0].get("ok") else ""
    for args in (["--solve"], ["solve"]):
        if re.search(rf"(?<![\w-]){re.escape(args[0])}\b", usage):
            attempts.append(run(app, args=args))
    for r in attempts:
        if r.get("ok") and river_solution(r["out"])[0]:
            return "pass", river_solution(r["out"])[1]
    d = dialog(app, ["solve", "exit"])
    if d and "solve" in d["marks"] and river_solution(after(d, "solve"))[0]:
        return "pass", "dialog (solve): " + river_solution(after(d, "solve"))[1]
    last = attempts[-1]
    if not last.get("ok"):
        return "not_runnable", last.get("reason")
    out = attempts[0]["out"]
    if re.search(r"(?i)(select|choose|enter)\b[^\n]*\bmove", out):
        return "fail", "interactive: the user chooses the moves; the program does not solve the puzzle"
    crash = crash_line(last["out"])
    return "fail", (f"crashes: {crash}" if crash else river_solution(last["out"])[1])


def crash_line(text: str) -> str | None:
    """The exception line of a Python traceback in the output, if any."""
    if "Traceback (most recent call last)" not in text:
        return None
    lines = [l for l in text.split("Traceback (most recent call last)")[-1].splitlines() if l.strip()]
    return next((l.strip() for l in reversed(lines) if re.match(r"\s*\w+(\.\w+)*(Error|Exception)\b", l)), lines[-1].strip())


def after(result: dict, goal: str) -> str:
    """Output produced after the menu option for `goal` was chosen."""
    mark = result["marks"].get(goal)
    return result["out"][mark:] if mark is not None else ""


def dialog_add_list(app: Path, token: str, two_runs: bool, view_goal: str = "list"):
    if two_runs:
        first = dialog(app, ["add", "exit"], token)
        second = dialog(app, [view_goal, "exit"], token)
        if first and second and "add" in first["marks"] and view_goal in second["marks"]:
            ok = token in after(second, view_goal)
            crash = "" if ok else (crash_line(first["out"] + second["out"]) or "")
            return ("pass" if ok else "fail"), f"dialog: add (run 1), {view_goal} (run 2): " + (
                "found" if ok else "not found" + (f"; crashes: {crash}" if crash else ""))
        return None
    r = dialog(app, ["add", view_goal, "exit"], token)
    if r and "add" in r["marks"] and view_goal in r["marks"]:
        ok = token in after(r, view_goal)
        crash = "" if ok else (crash_line(r["out"]) or "")
        return ("pass" if ok else "fail"), f"dialog: add, {view_goal}: " + (
            "found" if ok else "not found" + (f"; crashes: {crash}" if crash else ""))
    return None


def with_dialog_first(dialog_check, fallback):
    def check(app):
        result = dialog_check(app)
        return result if result is not None else fallback(app)
    return check


def dialog_test5(app: Path):
    puzzle = "530070000600195000098000060800060003400803001700020006060000280000419005000080079"
    rows = [puzzle[i:i + 9] for i in range(0, 81, 9)]
    driven = False
    # one option that both reads and solves, or separate options to enter and to solve
    for goals, mark in ((["solve", "exit"], "solve"), (["input", "solve", "exit"], "input")):
        r = dialog(app, goals, rows=list(rows))
        if r and mark in r["marks"]:
            driven = True
            if valid_grid(after(r, mark)):
                return "pass", f"dialog ({' / '.join(goals[:-1])}): valid solved grid"
    return ("fail", "dialog: no valid solved grid") if driven else None


def _numbers(text: str) -> set[float]:
    return {round(float(x.replace(",", "")), 2) for x in re.findall(r"\d[\d,]*\.\d+|\d[\d,]*", text)
            if x.replace(",", "").replace(".", "", 1).isdigit()}


def dialog_test6(app: Path):
    before = dialog(app, ["summary", "exit"], token="Lunch" + TOKEN)
    r = dialog(app, ["add", "summary", "exit"], token="Lunch" + TOKEN)
    if r and "add" in r["marks"] and "summary" in r["marks"]:
        shown = _numbers(after(r, "summary"))
        prior = _numbers(after(before, "summary")) if before and "summary" in before["marks"] else set()
        ok = 4711.25 in shown or any(round(p + 4711.25, 2) in shown for p in prior)
        return ("pass" if ok else "fail"), "dialog: summary before and after adding 4711.25: " + (
            "reflected" if ok else "not reflected")
    return None


CHECKS = {
    "TEST-1": check_test1,
    "TEST-2": with_dialog_first(lambda app: dialog_add_list(app, TOKEN, False),
                                lambda app: check_add_list(app, [[TOKEN]], TOKEN)),
    "TEST-3": with_dialog_first(lambda app: dialog_add_list(app, TOKEN, True),
                                lambda app: check_add_list(app, [[TOKEN], [TOKEN, TOKEN]], TOKEN, two_runs=True)),
    "TEST-4": check_test4,
    "TEST-5": with_dialog_first(dialog_test5, check_test5),
    "TEST-8": check_test8,
    # amount, category, description in the three possible positions of the amount
    "TEST-6": with_dialog_first(dialog_test6, lambda app: check_add_list(app, [["4711.25", "Food", TOKEN, ""], ["Food", "4711.25", TOKEN, ""],
                                              [TOKEN, "Food", "4711.25", ""]], "4711.25",
                                                                listers=("summary", "report", "list", "show", "ls"))),
}


def judge(test_id: str, label: str, run_dir: Path, fragment: dict | None, envinfo: dict) -> tuple[str, str]:
    """(outcome, detail) of one archived run."""
    global DECLARED_ENTRY, STDLIB_VARIANT, APP_PY
    app = run_dir / "generated_app"
    DECLARED_ENTRY = declared_entry(run_dir)
    STDLIB_VARIANT = "stdlib" in label
    APP_PY = envinfo.get("python")
    if not app.exists():
        return "not_runnable", "no generated app"
    if is_gui(app):
        # A graphical program cannot be driven through standard input; launching it
        # repeatedly would only open windows on the operator's desktop.
        return "not_drivable", "graphical user interface"
    if why := uninvoked_reason(fragment):
        return "fail", f"program does nothing when run: {why}"
    if err := startup_error(app):
        return "not_runnable", f"program fails at start: {err}" + (
            f" (not installable: {', '.join(envinfo['failed'])})" if envinfo.get("failed") else "")
    work = Path(tempfile.mkdtemp(prefix="fa_"))
    shutil.copytree(app, work / "app")
    try:
        return CHECKS[test_id](work / "app")
    finally:
        shutil.rmtree(work, ignore_errors=True)
