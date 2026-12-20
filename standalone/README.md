# Standalone reference evaluation layer

Recomputes published results from the archived evidence, without the Prometheon implementation. Python 3.11 (the version
of the archived results), standard library only; the gate replay also needs ErgoAI 3.0 (`ERGOROOT`, `XSB_BIN`).

```
python -m prometheon_eval analysis --runs <runs> --out <dir>
python -m prometheon_eval facts    --runs <runs> --out <dir>
python -m prometheon_eval delivery --runs <runs> --out <dir>
python -m prometheon_eval gate     --runs <runs> --kb <knowledge base> --out <dir>
python -m prometheon_eval structural --runs <runs> --suite <prometheon_tests.json> --out <dir>
python -m prometheon_eval.name_defects --runs <runs> --out <dir> [--envs <virtual environments>]
python -m prometheon_eval.oracles functional|security --runs <runs> --out <dir> --envs <cache directory> [--labels a,b] [--tests TEST-1,TEST-5]
```

The first six commands read archived files and execute none of them (`name_defects --envs` imports installed libraries).
**`oracles` executes unreviewed programs written by language models.** Run it only in a disposable virtual machine or
profile without credentials, private files, or agent and SSH access, with the network blocked from outside (loopback is needed). Inside it, each program
runs under a guard (`sandbox_env.py`), which is defence in depth and not a guarantee:

| What the guard is meant to ensure: the program | How |
|---|---|
| sees no API key, token or other variable of the caller | the environment is built from a short list of system variables |
| cannot read your files | reading is refused outside its own copy, the interpreter and the system directory |
| cannot change anything outside its own copy | writing, renaming and deleting are refused; home, data and temporary directories are its own |
| reaches no other host | connections and name lookups are refused, except on the local machine (needed by servers under test) |
| starts no other program | only the guarded Python interpreter |

Before the first program runs, the sandbox is tested with an invented credential and reserved addresses. If a test fails, nothing is
executed. Every refusal is listed in the output (`refused_by_sandbox`).

**Limits.** The guard is an audit hook inside Python. It stops what a program does by design or by mistake. It does not stop code
written to escape, for example native code called through `ctypes`. Memory and disk use are not limited (run time is). A server under test that listens
on all interfaces can be reached from your local network for a few seconds. Chrome (TEST-4) is restricted by its own settings to
the local machine. The separation from your system must come from the virtual machine, not from this guard.

`--envs` names the directory of the application environments. Building a missing one downloads packages, can execute code of theirs outside
the sandbox, and happens only with `--allow-install` (without credentials; versions not pinned). Tested on Windows 11 only. TEST-4
needs Playwright and Google Chrome.

`--overlay <dir>` names a tree of publication derivatives that take precedence over the files below `--runs`.
Inputs, outputs, algorithms and limits of each component: `CONTRACTS.md`.
