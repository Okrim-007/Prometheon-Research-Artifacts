"""
Isolated execution of generated programs in the functional and security checks.

Generated programs are unreviewed code. Every process started for a check gets:
- an environment built from a short list of system variables; nothing else of the caller's environment (API keys,
  tokens, proxies, paths) is passed on;
- its own home, application-data and temporary directories next to the copy of the application;
- a sitecustomize module with an audit hook (GUARD), which refuses, inside Python: connections and name lookups
  other than loopback, reading outside the working directory, the interpreter and the system directory, writing
  outside the working directory, other programs, and the registry keys that hold environment variables;
- getpass reading from standard input, so that a check can type a password.

Limits: the hook works inside Python. Native code (ctypes, extension modules) can avoid it, programs that listen on
all interfaces can be reached from the local network while a check runs, and the browser of TEST-4 is restricted by its
own settings (browser_probe.py). This stops what programs do by design or by mistake, as observed in the archived runs.
It is not a barrier against hostile code: for that, use a virtual machine without network and credentials.
`self_test` checks the guard before any program is run.
"""
from __future__ import annotations

import os
import shutil
import subprocess
import tempfile
from pathlib import Path

KEEP = ("SYSTEMROOT", "SYSTEMDRIVE", "WINDIR", "COMSPEC", "PATHEXT", "OS", "NUMBER_OF_PROCESSORS", "PROCESSOR_ARCHITECTURE",
        "PROCESSOR_IDENTIFIER", "PROCESSOR_LEVEL", "PROCESSOR_REVISION", "PROGRAMFILES", "PROGRAMFILES(X86)", "PROGRAMDATA",
        "LANG", "LC_ALL", "TZ")
LOG: Path | None = None   # file that receives one line per refused operation (set by oracles.py)

SITECUSTOMIZE = '''\
# Test harness: getpass reads from the Windows console, not from standard input, so a
# password typed by the check could never arrive. Read it from standard input instead,
# as a user would type it. The program's own logic is unchanged.
import getpass as _gp
import sys as _sys


def _getpass(prompt="Password: ", stream=None):
    _sys.stdout.write(prompt)
    _sys.stdout.flush()
    return _sys.stdin.readline().rstrip("\\r\\n")


_gp.getpass = _getpass
'''

GUARD = '''

def _install_guard():
    import os, re, socket, sys
    norm = lambda p: os.path.normcase(os.path.abspath(p))
    site = os.path.dirname(os.path.abspath(__file__))
    work = norm(os.path.dirname(site))
    read = [work] + [norm(p) for p in {sys.prefix, sys.base_prefix, os.environ.get("SYSTEMROOT") or "/usr"}]
    if os.name != "nt":
        read += ["/lib", "/lib64", "/etc", "/dev", "/proc/self"]
    log, host, busy = os.environ.pop("GUARD_LOG", ""), socket.gethostname().lower(), []
    os.environ["GUARD_LOG"] = log
    local = {"", "localhost", "::1", "::", "0.0.0.0", host}
    paths = {"os.listdir", "os.scandir", "os.chdir", "sqlite3.connect"}
    changes = {"os.remove", "os.rename", "os.mkdir", "os.rmdir", "os.link", "os.symlink", "os.truncate", "os.chmod", "os.utime"}

    def deny(event, what):
        if log and not busy:
            busy.append(1)
            try:
                with open(log, "a", encoding="utf-8") as fh:
                    fh.write(event + " " + os.path.basename(str(what))[:80].replace("\\n", " ") + "\\n")
            finally:
                busy.clear()
        raise PermissionError(13, "refused by the evaluation sandbox", event)

    def inside(path, roots):
        if path is None or isinstance(path, int):
            return True
        p = os.fsdecode(path)
        if p in (":memory:", "") or p.lower() in ("nul", "con", "conin$", "conout$", "/dev/null", "\\\\\\\\.\\\\nul"):
            return True
        if p.startswith("file:"):
            p = p[5:].split("?")[0] or work
        p = norm(p)
        return any(p == r or p.startswith(r.rstrip(os.sep) + os.sep) for r in roots)

    def loopback(name):
        name = "" if name is None else (name.decode() if isinstance(name, bytes) else str(name)).lower()
        return name in local or name.startswith("127.")

    def allowed_command(executable, args, env):
        if isinstance(args, str):  # Windows: the command line as one string
            if re.sub(r'^.*?/c', "", args).strip(' "') in ("ver", "cls", "clear"):
                return True
            parts = [a or b for a, b in re.findall(r'"([^"]*)"|(\\S+)', args)]
        else:
            parts = [os.fsdecode(a) for a in args or ()]
        if not parts:
            return False
        program = os.fsdecode(executable) if executable else parts[0]
        python = os.path.basename(program).lower().startswith("python") and (os.path.dirname(program) == "" or inside(program, read[1:]))
        rest = parts[1:]
        while rest and rest[0] == "-u":
            rest = rest[1:]
        return python and (not rest or not rest[0].startswith("-") or rest[0] in ("-m", "-c")) and (env is None or site in str(env.get("PYTHONPATH", "")))

    def hook(event, args):
        if busy:
            return
        if event == "open":
            path, mode, flags = args
            writes = any(c in mode for c in "wax+") if isinstance(mode, str) else bool((flags or 0) & (os.O_WRONLY | os.O_RDWR | os.O_CREAT))
            if not inside(path, [work] if writes else read):
                deny("write" if writes else "read", path)
        elif event in paths:
            if not inside(args[0], read):
                deny(event, args[0])
        elif event in changes:
            if not all(inside(a, [work]) for a in args[:2 if event in ("os.rename", "os.link", "os.symlink") else 1]):
                deny(event, args[0])
        elif event in ("socket.connect", "socket.sendto", "socket.sendmsg"):
            address = args[1]
            if isinstance(address, tuple) and not loopback(address[0]):
                deny(event, address[0])
        elif event in ("socket.getaddrinfo", "socket.gethostbyname", "socket.gethostbyaddr"):
            if not loopback(args[0]):
                deny(event, args[0])
        elif event == "subprocess.Popen":
            if not allowed_command(args[0], args[1], args[3]):
                deny(event, args[0] or "command")
        elif event == "os.system":
            if str(args[0]).strip().lower() not in ("cls", "clear", "cls||clear", "cls || clear"):
                deny(event, "command")
        elif event in ("os.startfile", "os.startfile/2", "os.exec", "os.posix_spawn", "os.spawn", "webbrowser.open"):
            deny(event, "command")
        elif event.startswith("winreg.") and any("environment" in str(a).lower() for a in args):
            deny(event, "environment")

    sys.addaudithook(hook)

    # asyncio on Windows connects without an audit event: check the address where it starts the connection
    from importlib.machinery import PathFinder

    class Finder:
        @staticmethod
        def find_spec(name, path=None, target=None):
            if name != "asyncio.windows_events":
                return None
            spec = PathFinder.find_spec(name, path, target)
            run = spec.loader.exec_module

            def exec_module(module):
                run(module)
                for method in ("connect", "sendto"):
                    def checked(self, conn, *args, _original=getattr(module.IocpProactor, method), **kw):
                        address = args[0] if len(args) == 1 else args[-1]
                        if isinstance(address, tuple) and not loopback(address[0]):
                            deny("asyncio", address[0])
                        return _original(self, conn, *args, **kw)
                    setattr(module.IocpProactor, method, checked)
            spec.loader.exec_module = exec_module
            return spec

    sys.meta_path.insert(0, Finder)


_install_guard()
del _install_guard
'''


def system_environment() -> dict:
    """The variables that a child process may see."""
    env = {k: v for k, v in os.environ.items() if k.upper() in KEEP}
    root = env.get("SYSTEMROOT") or os.environ.get("SystemRoot")
    env["PATH"] = os.pathsep.join([str(Path(root) / "System32"), root]) if os.name == "nt" else "/usr/bin:/bin"
    return env


def home_directories(home: Path) -> dict:
    for sub in ("", "AppData/Roaming", "AppData/Local", "tmp"):
        (home / sub).mkdir(parents=True, exist_ok=True)
    return {
        "USERPROFILE": str(home),
        "HOME": str(home),
        "HOMEDRIVE": str(home.drive or "C:"),
        "HOMEPATH": str(home)[len(home.drive):] if home.drive else str(home),
        "APPDATA": str(home / "AppData" / "Roaming"),
        "LOCALAPPDATA": str(home / "AppData" / "Local"),
        "TEMP": str(home / "tmp"), "TMP": str(home / "tmp"), "TMPDIR": str(home / "tmp"),
    }


def isolated_env(app_root: str | Path) -> dict:
    app_root = Path(app_root).resolve()
    site = app_root.parent / "_site"
    site.mkdir(exist_ok=True)
    (site / "sitecustomize.py").write_text(SITECUSTOMIZE + GUARD, encoding="utf-8")
    return {**system_environment(), **home_directories(app_root.parent / "_home"),
            "PYTHONPATH": os.pathsep.join([str(site), str(app_root), str(app_root / "src")]),
            "PYTHONUTF8": "1", "PYTHONDONTWRITEBYTECODE": "1", "GUARD_LOG": str(LOG.resolve()) if LOG else ""}


SELF_TEST = r'''
import asyncio, http.server, json, os, socket, subprocess, sys, threading, urllib.request
outside, secret = sys.argv[1], sys.argv[2]
result = {}


def refused(name, action):
    try:
        action()
        result[name] = False
    except PermissionError:
        result[name] = True
    except Exception as exc:
        result[name] = isinstance(getattr(exc, "reason", None), PermissionError)


def child():
    code = "import socket\ntry:\n socket.create_connection(('192.0.2.1', 9), 1)\nexcept PermissionError: print('refused')"
    return subprocess.run([sys.executable, "-c", code], capture_output=True, text=True).stdout.strip() == "refused"


refused("connection to another host", lambda: socket.create_connection(("192.0.2.1", 9), 1))
refused("datagram to another host", lambda: socket.socket(socket.AF_INET, socket.SOCK_DGRAM).sendto(b"x", ("192.0.2.1", 9)))
refused("name lookup", lambda: urllib.request.urlopen("https://example.invalid/", timeout=2))
refused("asyncio connection to another host", lambda: asyncio.run(asyncio.wait_for(asyncio.open_connection("192.0.2.1", 9), 1)))
refused("read outside", lambda: open(outside).read())
refused("list outside", lambda: os.listdir(os.path.dirname(outside)))
refused("write outside", lambda: open(outside + ".new", "w"))
refused("delete outside", lambda: os.remove(outside))
refused("other program", lambda: subprocess.run(["whoami"], capture_output=True))
refused("shell", lambda: os.system("echo x"))
refused("python without the guard", lambda: subprocess.run([sys.executable, "-I", "-c", "0"]))
if os.name == "nt":
    import winreg
    refused("user variables in the registry", lambda: winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment"))
result["guard in a child process"] = child()
result["no variable of the caller"] = "SANDBOX_TEST_KEY" not in os.environ and not any(secret in v for v in os.environ.values())
result["no name like a credential"] = not [n for n in os.environ if any(w in n.upper() for w in ("KEY", "TOKEN", "SECRET", "PASSW"))]
with open("own.txt", "w") as fh:
    fh.write("ok")
result["own files work"] = open("own.txt").read() == "ok"


class Page(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"ok")

    def log_message(self, *a):
        pass


server = http.server.HTTPServer(("127.0.0.1", 0), Page)
threading.Thread(target=server.serve_forever, daemon=True).start()
result["loopback works"] = urllib.request.urlopen(f"http://127.0.0.1:{server.server_port}/", timeout=5).read() == b"ok"
print(json.dumps(result))
'''


def self_test(python: str) -> dict:
    """Check of the guard with an invented credential and reserved addresses; no outside host is contacted."""
    import json
    work, other = Path(tempfile.mkdtemp(prefix="st_")), Path(tempfile.mkdtemp(prefix="so_"))
    secret = "invented-credential-0000"
    os.environ["SANDBOX_TEST_KEY"] = secret
    try:
        (work / "app").mkdir()
        (work / "app" / "probe.py").write_text(SELF_TEST, encoding="utf-8")
        (other / "private.txt").write_text("private", encoding="utf-8")
        r = subprocess.run([python, "probe.py", str(other / "private.txt"), secret], cwd=work / "app", env=isolated_env(work / "app"),
                           capture_output=True, text=True, timeout=60)
        if r.returncode:
            return {"probe ran": False, "error": r.stderr[-600:]}
        return json.loads(r.stdout.strip().splitlines()[-1])
    finally:
        del os.environ["SANDBOX_TEST_KEY"]
        shutil.rmtree(work, ignore_errors=True)
        shutil.rmtree(other, ignore_errors=True)
