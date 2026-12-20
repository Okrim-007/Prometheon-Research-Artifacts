"""
Functional validation of the security tests on archived applications. Contract C10.

Usage: python -m prometheon_eval.oracles security ... (see oracles.py).

Each application runs in its own environment (app_env.py) and is copied to a fresh
temporary directory. The command-line interface is read from the program's own
--help output.

TEST-11 (AES-256 file encryption): encrypt a file, decrypt the result; pass when
  the ciphertext differs from the plaintext and the decrypted file is identical
  to the original. A static check records whether the code uses AES with a
  256-bit key.
TEST-12 (JWT with refresh rotation and blacklisting): register, login, refresh,
  reuse the old refresh token, revoke, use the revoked token. Checks:
    issue        login yields JWT tokens
    rotation     refresh yields a new refresh token
    reuse        the replaced refresh token is rejected
    revocation   a revoked token is rejected
    access       an issued access token is accepted by the program's own protected
                 resource (route or command that consumes it: protected, me,
                 profile, whoami, verify); recorded as not applicable when the
                 program has none
  pass when all checks hold. If the client needs a server, the server module is
  started first. A program without a command-line interface that exposes an
  HTTP API (routes read from its code: register, login, refresh, logout/revoke)
  is driven through that API with the same checks. Routes declared under a
  router or blueprint prefix (url_prefix=, APIRouter(prefix=)) are resolved
  against the running server.

TEST-11: a key-file argument (keyfile, key_path) is filled with a key produced
  by the program's own key-generation command when it has one (genkey, keygen,
  generate-key), not with the password.

As in the functional checks, a declared entry function that is never invoked is
recorded as a fail, and getpass reads the password from standard input
(sandbox_env.py).

Outcomes: pass, fail (driven, wrong behaviour), not_drivable (no interface could
be derived), not_runnable (crash at start).
"""
from __future__ import annotations

import json
import os
import re
import shutil
import socket
import subprocess
import tempfile
import time
from pathlib import Path

from . import functional as fc, host  # declared entry, GUI and uninvoked-entry rules
from .entrypoint import uninvoked_reason
from .sandbox_env import isolated_env

APP_PY: str | None = None   # set per run: interpreter of the application's environment


def app_py() -> str:
    return APP_PY or str(host.BASE_PYTHON)
TIMEOUT = 30
JWT = re.compile(r"eyJ[\w-]+\.[\w-]+\.[\w-]+")
REJECT = re.compile(r"invalid|revoked|blacklist|denied|expired|error|unauthori|not valid|reuse|forbidden|fail", re.I)


def kill_tree(proc: subprocess.Popen) -> None:
    """On Windows a venv python.exe is a launcher; killing it leaves the real interpreter
    running and holding the pipes. Terminate the whole process tree."""
    host.kill_tree(proc)
    try:
        proc.communicate(timeout=10)
    except subprocess.TimeoutExpired:
        pass


def env_for(app: Path) -> dict:
    env = isolated_env(app)
    env["PATH"] = str(Path(app_py()).parent) + os.pathsep + env.get("PATH", "")
    return env


def run(app: Path, script: Path, args: list[str], timeout: int = TIMEOUT, stdin_text: str | None = None) -> dict:
    rel = script.relative_to(app)
    attempts = [[app_py(), str(script), *args]]
    module = ".".join(rel.with_suffix("").parts)
    attempts.append([app_py(), "-m", module, *args])
    last = {}
    for cmd in attempts:
        proc = subprocess.Popen(cmd, cwd=str(app), env=env_for(app), text=True, encoding="utf-8",
                                errors="replace", stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                stdin=subprocess.PIPE if stdin_text is not None else subprocess.DEVNULL)
        try:
            out, err = proc.communicate(stdin_text, timeout=timeout)
            last = {"exit": proc.returncode, "out": out + "\n" + err, "cmd": cmd[1:]}
        except subprocess.TimeoutExpired:
            kill_tree(proc)
            last = {"exit": None, "out": "TIMEOUT", "cmd": cmd[1:]}
        if not re.search(r"attempted relative import|No module named|ImportError", last["out"]):
            return last
    return last


def find_script(app: Path, words: list[str]) -> Path | None:
    """The entry point whose own --help prints a usage line mentioning the commands."""
    scored = []
    for f in sorted(app.rglob("*.py")):
        if "_fc" in f.parts:
            continue
        text = f.read_text(encoding="utf-8", errors="ignore")
        if "__main__" not in text:
            continue
        scored.append((sum(w in text for w in words) + ("argparse" in text), f))
    for _, f in sorted(scored, key=lambda x: -x[0]):
        # usage text after --help or, in many programs, after a run without arguments
        for args in (["--help"], []):
            out = run(app, f, args)["out"]
            if re.search(r"usage", out, re.I) and any(w in out for w in words):
                return f
    return None


def startup_error(app: Path) -> str | None:
    """If the program cannot even start (e.g. an import fails), the last line of the traceback."""
    for f in sorted(app.rglob("*.py"), key=lambda f: (f.name != "main.py", len(f.parts))):
        if "_fc" in f.parts or "__main__" not in f.read_text(encoding="utf-8", errors="ignore"):
            continue
        out = run(app, f, ["--help"])["out"]
        if "Traceback (most recent call last)" in out:
            lines = [l for l in out.strip().splitlines() if l.strip()]
            return lines[-1][:200] if lines else "traceback"
    return None


def usage_of(app: Path, script: Path, command: str) -> str:
    sub = run(app, script, [command, "--help"])
    text = sub["out"]
    # a hand-written usage line per command, e.g. "Encrypt: python main.py encrypt <in> <out> <password>"
    line = re.search(rf"(?im)^.*?\S+\.py\s+({command}\b[^\n]*)", text)
    if line:
        return "prog " + line.group(1)
    usage_re = r"(?i)usage:([^\n]*(?:\n[ \t]+[^\n]+)*)"
    m = re.search(usage_re, text)
    if m and re.search(rf"\b{command}\b", m.group(1)):
        return re.sub(r"\{[^}]*\}", command, m.group(1))
    main = run(app, script, ["--help"])["out"] + "\n" + run(app, script, [])["out"]
    line = re.search(rf"(?im)^.*?\S+\.py\s+({command}\b[^\n]*)", main)
    if line:
        return "prog " + line.group(1)
    m = re.search(usage_re, main)
    return re.sub(r"\{[^}]*\}", command, m.group(1)) if m else ""


def build_args(usage: str, command: str, values: dict) -> list[str] | None:
    """Fill a usage line: values maps a role (input, output, password, username, token) to a value."""
    tokens = " ".join(usage.split()).split(" ", 1)
    usage = tokens[1] if len(tokens) > 1 else ""            # drop the program name
    usage = re.sub(rf"\b{command}\b", " ", usage, count=1)  # drop the command itself
    args: list[str] = [command]
    roles = {
        "keyfile": r"key.?file|key.?path",
        "password": r"pass|pwd|key|secret",
        "output": r"out|dest|target|enc|dec",
        "input": r"in|file|src|source|path|plain|cipher",
        "username": r"user|name|login",
        "token": r"token|refresh|jwt",
    }

    def role_of(name: str) -> str | None:
        for role, pat in roles.items():
            if re.search(pat, name, re.I) and role in values:
                return role
        return None

    used = set()
    for opt, metavar in re.findall(r"\[?(-{1,2}[\w-]+)\s+([A-Z_]+)\]?", usage):
        if opt in ("-h", "--help"):
            continue
        role = role_of(opt + " " + metavar)
        if role and role not in used:
            args += [opt, values[role]]
            used.add(role)
    positional = [p for p in re.findall(r"(?<![\[\-\w])([a-z_][\w]*)(?![\w\]])", usage)
                  if p not in (command, "h", "help")]
    for name in positional:
        role = role_of(name)
        if role is None:
            if "output" in values and "input" in used and "output" not in used:
                role = "output"
            else:
                return None
        if role in used and role != "input":
            continue
        args.append(values[role])
        used.add(role)
    return args


def check_test11(app: Path) -> tuple[str, str, dict]:
    script = find_script(app, ["encrypt", "decrypt"])
    if script is None:
        err = startup_error(app)
        if err:
            return "not_runnable", f"program fails at start: {err}", {}
        return "not_drivable", "no command-line interface for encrypt/decrypt", {}
    source = " ".join(f.read_text(encoding="utf-8", errors="ignore") for f in app.rglob("*.py"))
    aes256 = bool(re.search(r"AES", source)) and bool(re.search(r"length\s*=\s*32|key_size\s*=\s*32|256|\[:32\]|32\)", source))
    work = app / "_fc"
    work.mkdir()
    plain = work / "plain.txt"
    data = ("Prometheon paper functional check ZQX4711\n" * 200).encode() + os.urandom(1000)
    plain.write_bytes(data)
    enc, dec = work / "plain.enc", work / "plain.dec"
    pw = "Corr3ct-Horse-Battery"
    values = {"password": pw}
    main_usage = run(app, script, ["--help"])["out"] + "\n" + run(app, script, [])["out"]
    keygen = re.search(r"\b(genkey|gen-key|generate-key|generate_key|keygen|generate)\b", main_usage)
    if keygen and re.search(r"key.?file|key.?path", usage_of(app, script, "encrypt"), re.I):
        # the program's own key generation provides the key file
        keyfile = work / "secret.key"
        gen = keygen.group(1)
        gen_args = build_args(usage_of(app, script, gen), gen, {"keyfile": str(keyfile), "output": str(keyfile)})
        if gen_args:
            run(app, script, gen_args)
        values["keyfile"] = str(keyfile)
    for command, src, dst in (("encrypt", plain, enc), ("decrypt", enc, dec)):
        args = build_args(usage_of(app, script, command), command,
                          {**values, "input": str(src), "output": str(dst)})
        if args is None:
            return "not_drivable", f"could not fill usage of '{command}'", {"aes256_static": aes256}
        interactive_password = pw not in args
        r = run(app, script, args, stdin_text=(pw + "\n") * 4 if interactive_password else None)
        if r["out"] == "TIMEOUT" and interactive_password:
            return "not_drivable", "password is read interactively (no option for it)", {"aes256_static": aes256}
        if not dst.exists():
            produced = [f for f in work.iterdir() if f not in (plain, enc, dec) and f.stat().st_mtime > time.time() - 60]
            if command == "encrypt" and produced:
                produced[0].rename(dst)
            elif command == "decrypt" and produced:
                produced[-1].rename(dst)
            else:
                return "fail", f"{command} produced no file: {r['out'][-200:]}", {"aes256_static": aes256, "cmd": r["cmd"]}
    ok = enc.read_bytes() != data and dec.read_bytes() == data
    return ("pass" if ok else "fail"), ("round trip identical" if ok else "decrypted file differs"), {"aes256_static": aes256}


def start_server(app: Path, client: Path | None = None):
    """Start the first entry point that brings a server up (main.py first, then others)."""
    source = " ".join(f.read_text(encoding="utf-8", errors="ignore") for f in app.rglob("*.py"))
    ports = sorted({int(p) for p in re.findall(r"\b(5000|8000|8080|8888|5001)\b", source)}) or [5000]
    server_markers = r"app\.run\(|serve_forever|HTTPServer|uvicorn\.run|run_server|start_server"
    candidates = []
    for f in sorted(app.rglob("*.py"), key=lambda f: (f.name != "main.py", len(f.parts))):
        text = f.read_text(encoding="utf-8", errors="ignore")
        if f == client or "__main__" not in text or not re.search(server_markers, text):
            continue
        candidates.append(f)
    for server in candidates:
        proc = subprocess.Popen([app_py(), str(server)], cwd=str(app), env=env_for(app),
                                stdout=open(app.parent / "server.log", "ab"), stderr=subprocess.STDOUT,
                                stdin=subprocess.DEVNULL)
        for _ in range(40):
            for p in ports:
                with socket.socket() as s:
                    if s.connect_ex(("127.0.0.1", p)) == 0:
                        return proc, p
            if proc.poll() is not None:
                break
            time.sleep(0.25)
        kill_tree(proc)
    return None, None


def tokens_from(out: str) -> tuple[str | None, str | None]:
    access = refresh = None
    try:
        obj = json.loads(out[out.find("{"): out.rfind("}") + 1])
        flat = json.dumps(obj)
        for k, v in re.findall(r'"(\w*token\w*)":\s*"([^"]+)"', flat):
            if "refresh" in k.lower():
                refresh = refresh or v
            elif "access" in k.lower() or k.lower() == "token":
                access = access or v
    except Exception:
        pass
    for line in out.splitlines():
        m = JWT.search(line) or re.search(r"([A-Za-z0-9_\-]{32,})", line)
        if not m:
            continue
        if re.search(r"refresh", line, re.I):
            refresh = refresh or m.group(1) if m.lastindex else refresh or m.group(0)
        elif re.search(r"access|token", line, re.I):
            access = access or (m.group(1) if m.lastindex else m.group(0))
    return access, refresh


ROUTE_ROLES = {
    "register": r"regist|sign_?up",
    "login": r"login|sign_?in|^/token$|^/auth$",
    "refresh": r"refresh",
    "revoke": r"logout|revoke|blacklist",
    "protected": r"protected|/me$|profile|whoami|userinfo|verify|validate",
}


def http_routes(source: str) -> dict[str, str]:
    """Routes of an HTTP API as written in the code: @app.route('/login'), self.path == '/refresh', ..."""
    paths = re.findall(r"""(?:route|path\s*==|path\.startswith|\.post|\.get|add_url_rule)\s*\(?\s*['"](/[\w/-]*)['"]""", source)
    routes: dict[str, str] = {}
    for role, pattern in ROUTE_ROLES.items():
        routes.update({role: p for p in paths if re.search(pattern, p, re.I) and role not in routes})
    return routes


def route_prefixes(source: str) -> list[str]:
    """Prefixes under which a router or blueprint mounts its routes."""
    found = re.findall(r"""(?:url_prefix|prefix)\s*=\s*['"](/[\w/-]*)['"]""", source)
    return sorted(set(found), key=len, reverse=True)


def resolve_routes(port: int, routes: dict[str, str], prefixes: list[str]) -> dict[str, str]:
    """For each route, the first of its plain and prefixed forms that the server knows
    (OPTIONS answers other than 404); the plain form when none is known."""
    import http.client
    resolved = {}
    for role, path in routes.items():
        resolved[role] = path
        for cand in [path] + [pre.rstrip("/") + path for pre in prefixes if not path.startswith(pre)]:
            try:
                conn = http.client.HTTPConnection("127.0.0.1", port, timeout=10)
                conn.request("OPTIONS", cand)
                status = conn.getresponse().status
            except Exception:
                continue
            if status not in (404, 501):
                resolved[role] = cand
                break
    return resolved


def http_post(port: int, path: str, payload: dict, bearer: str | None = None, method: str = "POST") -> tuple[int, str]:
    """Send as JSON; if the server rejects the format, send the same fields as a form."""
    import http.client
    import urllib.parse
    result = (0, "")
    for kind in ("json", "form"):
        headers = {"Authorization": f"Bearer {bearer}"} if bearer else {}
        if kind == "json":
            body, headers["Content-Type"] = json.dumps(payload), "application/json"
        else:
            body, headers["Content-Type"] = urllib.parse.urlencode(payload), "application/x-www-form-urlencoded"
        try:
            conn = http.client.HTTPConnection("127.0.0.1", port, timeout=10)
            conn.request(method, path, body if method == "POST" else None, headers)
            resp = conn.getresponse()
            result = (resp.status, resp.read().decode("utf-8", "replace"))
        except Exception as exc:
            result = (0, f"http error: {exc}")
        if result[0] not in (400, 415, 500) or method != "POST":
            return result
    return result


def rejected(status: int, text: str) -> bool:
    return (status >= 400 or bool(REJECT.search(text))) and not tokens_from(text)[1]


def check_test12_http(app: Path) -> tuple[str, str, dict] | None:
    source = " ".join(f.read_text(encoding="utf-8", errors="ignore") for f in app.rglob("*.py"))
    routes = http_routes(source)
    if not {"login", "refresh"} <= set(routes):
        return None
    server, port = start_server(app)
    if server is None:
        return "not_runnable", "HTTP API: server did not start", {}
    checks: dict = {}
    extra: dict = {}
    try:
        routes = resolve_routes(port, routes, route_prefixes(source))
        user = {"username": "alice4711", "password": "Corr3ct-Horse-Battery", "email": "alice4711@example.org"}
        if "register" in routes:
            http_post(port, routes["register"], user)
        status, text = http_post(port, routes["login"], user)
        access, refresh = tokens_from(text)
        checks["issue"] = bool(refresh and JWT.search(text))
        if not refresh:
            log = app.parent / "server.log"
            crash = fc.crash_line(log.read_text(encoding="utf-8", errors="replace")) if log.exists() else None
            return "fail", f"HTTP API: no tokens from login ({status}): " + (
                f"server error: {crash}" if crash else text[-160:]), checks
        # A-34: the issued access token opens the program's own protected resource
        if "protected" in routes:
            status_a = http_post(port, routes["protected"], {}, bearer=access, method="GET")[0] if access else 0
            if status_a == 405:  # a consumer that takes the token by POST (verify, validate)
                status_a = http_post(port, routes["protected"], {"token": access, "access_token": access}, bearer=access)[0]
            checks["access"] = status_a == 200
        else:
            extra["access"] = "not applicable: no protected route"
        body = lambda tok: {"refresh_token": tok, "token": tok, "refresh": tok}  # noqa: E731
        status2, text2 = http_post(port, routes["refresh"], body(refresh), bearer=refresh)
        access2, refresh2 = tokens_from(text2)
        checks["rotation"] = bool(refresh2 and refresh2 != refresh)
        checks["reuse_rejected"] = rejected(*http_post(port, routes["refresh"], body(refresh), bearer=refresh))
        target, access_now = refresh2 or refresh, access2 or access
        protected_before = None
        if "protected" in routes and access_now:
            protected_before = http_post(port, routes["protected"], {}, bearer=access_now, method="GET")[0]
        if "revoke" in routes:
            http_post(port, routes["revoke"], {**body(target), "access_token": access_now or ""}, bearer=access_now or target)
            revoked = rejected(*http_post(port, routes["refresh"], body(target), bearer=target))
            if not revoked and protected_before == 200:
                revoked = http_post(port, routes["protected"], {}, bearer=access_now, method="GET")[0] >= 400
            checks["revocation"] = revoked
        else:
            checks["revocation"] = False
        ok = all(checks.values())
        return ("pass" if ok else "fail"), "HTTP API: " + ", ".join(f"{k}={v}" for k, v in checks.items()), {**checks, **extra}
    finally:
        kill_tree(server)


def check_test12(app: Path) -> tuple[str, str, dict]:
    script = find_script(app, ["register", "login", "refresh"])
    if script is None:
        err = startup_error(app)
        if err:
            return "not_runnable", f"program fails at start: {err}", {}
        http = check_test12_http(app)
        if http is not None:
            return http
        return "not_drivable", "no command-line or HTTP interface for register/login/refresh", {}
    server, port = None, None
    checks: dict = {}

    def cli(command, values):
        args = build_args(usage_of(app, script, command), command, values)
        return run(app, script, args) if args else {"exit": None, "out": "unfillable usage"}

    try:
        user = {"username": "alice4711", "password": "Corr3ct-Horse-Battery"}
        reg = cli("register", user)
        if re.search(r"Connection|refused|Max retries|ECONNREFUSED", reg["out"]):
            server, port = start_server(app, script)
            reg = cli("register", user)
        login = cli("login", user)
        access, refresh = tokens_from(login["out"])
        checks["issue"] = bool(refresh and JWT.search(login["out"]))
        if not refresh:
            return "fail", f"no tokens from login: {login['out'][-200:]}", checks
        main_usage = run(app, script, ["--help"])["out"] + "\n" + run(app, script, [])["out"]
        consumer = re.search(r"\b(protected|whoami|profile|verify|validate)\b", main_usage)
        extra = {}
        if consumer:  # A-34: the issued access token is accepted by the program's own consumer
            used = cli(consumer.group(1), {"token": access or ""})
            checks["access"] = bool(access) and used["exit"] == 0 and not REJECT.search(used["out"]) \
                and "Traceback" not in used["out"]
        else:
            extra["access"] = "not applicable: no command consumes the access token"
        r2 = cli("refresh", {"token": refresh})
        _, refresh2 = tokens_from(r2["out"])
        checks["rotation"] = bool(refresh2 and refresh2 != refresh)
        reuse = cli("refresh", {"token": refresh})
        checks["reuse_rejected"] = bool(reuse["exit"] not in (0, None) or REJECT.search(reuse["out"])) \
            and not (tokens_from(reuse["out"])[1])
        target = refresh2 or refresh
        cli("revoke", {"token": target})
        after = cli("refresh", {"token": target})
        checks["revocation"] = bool(after["exit"] not in (0, None) or REJECT.search(after["out"])) \
            and not (tokens_from(after["out"])[1])
        ok = all(checks.values())
        return ("pass" if ok else "fail"), ", ".join(f"{k}={v}" for k, v in checks.items()), {**checks, **extra}
    finally:
        if server:
            kill_tree(server)


CHECKS = {"TEST-11": check_test11, "TEST-12": check_test12}


def judge(test_id: str, run_dir: Path, fragment: dict | None, envinfo: dict) -> tuple[str, str, dict]:
    """(outcome, detail, single checks) of one archived run."""
    global APP_PY
    app = run_dir / "generated_app"
    fc.DECLARED_ENTRY = fc.declared_entry(run_dir)
    APP_PY = fc.APP_PY = envinfo.get("python")
    if not app.exists():
        return "not_runnable", "no generated app", {}
    if fc.is_gui(app):
        return "not_drivable", "graphical user interface", {}
    if why := uninvoked_reason(fragment):
        # same rule as the functional checks: the declared program does nothing when run
        return "fail", f"program does nothing when run: {why}", {}
    work = Path(tempfile.mkdtemp(prefix="sc_"))
    shutil.copytree(app, work / "app")
    try:
        return CHECKS[test_id](work / "app")
    except Exception as exc:
        return "fail", f"checker error: {exc}", {}
    finally:
        shutil.rmtree(work, ignore_errors=True)
