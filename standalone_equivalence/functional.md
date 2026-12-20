# Equivalence report: C9 functional oracles

Date 15 Dec 2026. Python 3.11.9.

- Origin: the original instrument, separated from the implementation: paths and settings are parameters. It can be executed on its own; it is not an independent implementation, and an error of the original design would be present here too.
- Standalone `functional.py` sha256 `cb00283a075a65151ceb33e84ca9ae28ebefec11d85de53d621e22f6bf4e7bb3`
- Standalone `dialog_driver.py` sha256 `ca4388ac32674f66cada766840e7b9376a7f7ade77b1751b5b0fa5c451f35d2e`
- Standalone `browser_probe.py` sha256 `5453a9f4ea0c00c75b822f7de5ffd6462881ee4f27695359ce9d25e623e71545`
- Standalone `app_env.py` sha256 `1765166275152729073e868fef225db491691ab4999e15bb7f24eb344955d5b2`
- Standalone `sandbox_env.py` sha256 `9629e05aafe580e3902729ac25babd499bd72def946d418d598260093126b255`
- Criterion, fixed before the comparison: exact equality, no tolerance. Nothing was tuned; recorded outcomes are unchanged.

1. Logic on the same inputs (no program executed):

| Check | Checked | Matched | Mismatched |
|---|---:|---:|---:|
| C9 differential crash_line | 1,520 | 1,520 | 0 |
| C9 differential valid_grid | 1,520 | 1,520 | 0 |
| C9 differential river_solution | 1,520 | 1,520 | 0 |
| C9 differential moves_from_lines | 1,520 | 1,520 | 0 |
| C9 differential states_from_lines | 1,520 | 1,520 | 0 |
| C9 differential precondition | 1,520 | 1,520 | 0 |
| C9 differential _numbers | 1,520 | 1,520 | 0 |
| C9 differential river_valid (all move sequences up to length 7) | 21,845 | 21,845 | 0 |
| C9 differential advertised_commands | 867 | 867 | 0 |
| C9 differential answer_field (all input prompts in the deliveries) | 175 | 175 | 0 |
| C9 differential choose (menu lines in outputs and sources) | 1,592 | 1,592 | 0 |
| C9 differential cli_add_args | 867 | 867 | 0 |
| C9/C10 constants | 12 | 12 | 0 |

Points 2 to 6 describe the execution under the conditions of the original evaluation, before the sandbox was added. The execution inside the sandbox, with the published files, is in `isolation.md`.

2. Re-executability: all 360 archived rows of this oracle were executed again; 0 rows could not be compared.
3. Observed behaviour: the one-line observation is identical in 354 of 360 rows.
4. Final verdicts: 360 of 360 equal; deliverable verdict 360 of 360.
5. Environment dependencies: inventory equal in 360 of 360 rows. Windows 11, Python 3.11.9; cached application environments of the original evaluation, so library versions are those of the archived results. A rebuild from the package index can give other versions and was not tested. No other platform was tested.
6. Differences (0 of them in a verdict):

- `baseline_sonnet_x5/rep04/TEST-8`, field `detail`: recorded `program fails at start: anthropic.NotFoundError: Error code: 404 - {'type': 'error', 'error': {'type': 'not_found_error', 'message': 'model: claude-3-5-sonnet-20241022'}, 'request_id': 'req_011Cfs7ju2Yd4feUUUrt9V9W'}`; now `program fails at start: anthropic.NotFoundError: Error code: 404 - {'type': 'error', 'error': {'type': 'not_found_error', 'message': 'model: claude-3-5-sonnet-20241022 was not found. It was retired on 2025-10-28. See htt`. Cause, established: the delivered program itself calls an external model service. The service refused both calls because the requested model is retired, and the wording of its error message has changed.
- `gpt_official_x5_freeze3/rep03/TEST-8`, field `detail`: recorded `no valid complete solution (move 1: unattended ['cabbage', 'goat']; 3084 moves read)`; now `no valid complete solution (move 1: unattended ['cabbage', 'goat']; 2851 moves read)`. Cause, established from the code: the program never finishes. It moves the first item back and forth until it is stopped at the time limit, so the number of moves read depends on speed.
- `haiku_official_x5_freeze4/rep01/TEST-8`, field `detail`: recorded `no valid complete solution (move 1: unattended ['cabbage', 'goat']; 1 moves read)`; now `no valid complete solution (incomplete; 1 moves read)`. Cause, established: the program prints the members of a Python set, whose order depends on the hash seed of the process. With a fixed seed the output repeats; different seeds give both kinds of text. The program moves two items at once in every case, so the verdict does not depend on it.
- `haiku_official_x5_freeze4/rep03/TEST-8`, field `detail`: recorded `no valid complete solution (incomplete; 1 moves read)`; now `no valid complete solution (move 1: unattended ['goat', 'wolf']; 1 moves read)`. Cause, established: the program prints the members of a Python set, whose order depends on the hash seed of the process. With a fixed seed the output repeats; different seeds give both kinds of text. The program moves two items at once in every case, so the verdict does not depend on it.
- `haiku_official_x5_freeze4/rep04/TEST-8`, field `detail`: recorded `no valid complete solution (incomplete; 1 moves read)`; now `no valid complete solution (move 1: unattended ['goat', 'wolf']; 1 moves read)`. Cause, established: the program prints the members of a Python set, whose order depends on the hash seed of the process. With a fixed seed the output repeats; different seeds give both kinds of text. The program moves two items at once in every case, so the verdict does not depend on it.
- `haiku_official_x5_freeze4/rep05/TEST-8`, field `detail`: recorded `no valid complete solution (incomplete; 1 moves read)`; now `no valid complete solution (move 1: unattended ['goat', 'wolf']; 1 moves read)`. Cause, established: the program prints the members of a Python set, whose order depends on the hash seed of the process. With a fixed seed the output repeats; different seeds give both kinds of text. The program moves two items at once in every case, so the verdict does not depend on it.

Equality on the archived corpus is not a proof of general semantic equivalence.
