"""The additional check of sonnet_official_x5_freeze4/rep02/TEST-12, as a repeatable script: the program's own commands, inside
the sandbox, with a chosen pause between login and refresh. Usage: manual_check.py <generated_app> <python> -> JSON"""
import json, shutil, subprocess, sys, tempfile, time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "standalone"))
from prometheon_eval.sandbox_env import isolated_env  # noqa: E402

app, python = Path(sys.argv[1]), sys.argv[2]


def check(pause):
    work = Path(tempfile.mkdtemp(prefix="mc_"))
    try:
        shutil.copytree(app, work / "app")

        def cli(*args):
            r = subprocess.run([python, "-m", "src.cli", *args], cwd=work / "app", env=isolated_env(work / "app"), capture_output=True, text=True)
            return json.loads(r.stdout)

        while time.time() % 1 > 0.2:   # start early in a second, so that a pause of 0 stays within it as far as possible
            time.sleep(0.01)
        cli("register", "bob", "Corr3ct-Horse-Battery")
        while time.time() % 1 > 0.2:
            time.sleep(0.01)
        one = cli("login", "bob", "Corr3ct-Horse-Battery")
        time.sleep(pause)
        two = cli("refresh", one["refresh_token"])
        old = cli("refresh", one["refresh_token"])
        access = cli("verify", two["access_token"])["success"]
        out = cli("logout", two["access_token"])["success"]
        return {"pause_s": pause, "issue": one["success"], "access": access, "rotation": two["refresh_token"] != one["refresh_token"],
                "reuse_rejected": not old["success"], "logout": out,
                "revocation_refresh_token": not cli("refresh", two["refresh_token"])["success"],
                "revocation_access_token": not cli("verify", two["access_token"])["success"]}
    finally:
        shutil.rmtree(work, ignore_errors=True)


print(json.dumps([check(p) for p in (1.2, 1.2, 1.2, 0, 0, 0)], indent=1))
