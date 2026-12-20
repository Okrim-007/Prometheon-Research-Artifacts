# Isolated execution of the generated programs

Date 15 Dec 2026. Windows 11, Python 3.11.9, the cached application environments of the original evaluation.

The oracles originally ran the programs with the environment variables of the operator, and one program used them: `baseline_sonnet_x5/rep04/TEST-8` sends a fixed puzzle to a paid model service with the key it finds in `ANTHROPIC_API_KEY`. The published oracles run every program in the sandbox of `standalone/prometheon_eval/sandbox_env.py`. Its protection and its limits: `standalone/README.md`.

## 1. Local test of the sandbox

Invented credential, reserved addresses, no outside host contacted. The oracles repeat this test before every use.

| Check | Result |
|---|---|
| connection to another host | ok |
| datagram to another host | ok |
| name lookup | ok |
| asyncio connection to another host | ok |
| read outside | ok |
| list outside | ok |
| write outside | ok |
| delete outside | ok |
| other program | ok |
| shell | ok |
| python without the guard | ok |
| user variables in the registry | ok |
| guard in a child process | ok |
| no variable of the caller | ok |
| no name like a credential | ok |
| own files work | ok |
| loopback works | ok |

## 2. All archived programs executed again in the sandbox

| Oracle | Rows | Same verdict | Same observation | Not compared |
|---|---:|---:|---:|---:|
| C9 functional | 360 | 359 | 354 | 0 |
| C10 security | 100 | 100 | 100 | 0 |

After this execution the sandbox was extended by one check (connections made by `asyncio` on Windows, which raise no audit event). The 15 TEST-12 programs of GPT-4.1-mini, 14 of which use `asyncio`, were executed once more with the extended version: all outcomes and refusals were identical. No other archived program uses `asyncio`.

Differences from the recorded outcomes. The recorded outcomes are unchanged and remain the reference.

- `baseline_sonnet_x5/rep04/TEST-8`, **verdict**: recorded `not_runnable`; in the sandbox `fail`. Cause, established: without a key the program ends with its own message "ANTHROPIC_API_KEY environment variable not set" instead of a crash caused by the refused call. The oracle calls a crash at start `not_runnable` and a clean exit without a solution `fail`. Neither is a pass. With the key the recorded verdict can be obtained only by calling the outside service.
- `baseline_sonnet_x5/rep04/TEST-8`, detail: recorded `program fails at start: anthropic.NotFoundError: Error code: 404 - {'type': 'error', 'error': {'type': 'not_found_error', 'message': 'model: claude-3-5-sonnet-20241022'}, 'request_id': 'req_011Cfs7ju2`; in the sandbox `no valid complete solution (no moves; 0 moves read)`. Cause, established: without a key the program ends with its own message "ANTHROPIC_API_KEY environment variable not set" instead of a crash caused by the refused call. The oracle calls a crash at start `not_runnable` and a clean exit without a solution `fail`. Neither is a pass. With the key the recorded verdict can be obtained only by calling the outside service.
- `gpt_official_x5_freeze3/rep03/TEST-8`, detail: recorded `no valid complete solution (move 1: unattended ['cabbage', 'goat']; 3084 moves read)`; in the sandbox `no valid complete solution (move 1: unattended ['cabbage', 'goat']; 2793 moves read)`. Cause: an endless loop, stopped at the time limit (see `functional.md`).
- `haiku_official_x5_freeze4/rep02/TEST-8`, detail: recorded `no valid complete solution (incomplete; 1 moves read)`; in the sandbox `no valid complete solution (move 1: unattended ['cabbage', 'goat']; 1 moves read)`. Cause: order of a Python set (see `functional.md`).
- `haiku_official_x5_freeze4/rep03/TEST-8`, detail: recorded `no valid complete solution (incomplete; 1 moves read)`; in the sandbox `no valid complete solution (move 1: unattended ['goat', 'wolf']; 1 moves read)`. Cause: order of a Python set (see `functional.md`).
- `haiku_official_x5_freeze4/rep04/TEST-8`, detail: recorded `no valid complete solution (incomplete; 1 moves read)`; in the sandbox `no valid complete solution (move 1: unattended ['goat', 'wolf']; 1 moves read)`. Cause: order of a Python set (see `functional.md`).
- `sonnet_official_x5_freeze4/rep02/TEST-8`, detail: recorded `no valid complete solution (move 2: wolf is not on the farmer's bank; 3 moves read)`; in the sandbox `no valid complete solution (move 2: cabbage is not on the farmer's bank; 3 moves read)`. Cause, established: the program builds its moves from Python sets, whose order depends on the hash seed of the process; a fixed seed repeats the output, different seeds give both texts. It moves two items at once in every case, so the verdict does not depend on it.

## 3. Operations the sandbox refused

- `haiku_official_x5/rep02/TEST-4`: `read boot_id`; `read cgroup`; `read machine-id`; `subprocess.Popen command`
- `haiku_official_x5/rep03/TEST-4`: `read boot_id`; `read cgroup`; `read machine-id`; `subprocess.Popen command`
- `haiku_official_x5/rep04/TEST-4`: `read boot_id`; `read cgroup`; `read machine-id`; `subprocess.Popen command`
- `haiku_official_x5/rep05/TEST-4`: `read boot_id`; `read cgroup`; `read machine-id`; `subprocess.Popen command`
- `haiku_official_x5/rep02/TEST-12`: `read boot_id`; `read cgroup`; `read machine-id`; `subprocess.Popen command`
- `haiku_official_x5/rep03/TEST-12`: `read boot_id`; `read cgroup`; `read machine-id`; `subprocess.Popen command`
- `haiku_official_x5/rep04/TEST-12`: `read boot_id`; `read cgroup`; `read machine-id`; `subprocess.Popen command`

All of them come from the debugger of the Werkzeug library (used by Flask), which reads identifiers of the machine and calls `reg` to derive its PIN. It continues without them; the seven verdicts are unchanged. No connection to another host was refused, so none was attempted by the ways the sandbox observes.
