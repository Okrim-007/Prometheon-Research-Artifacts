# Equivalence report: C2 environment

Date 15 Dec 2026. Python 3.11.9. Numbers: `equivalence.json` (`tools/check_equivalence.py`).

- Replaces: `delivery_completeness.py`, parts of `environment_check.py` (core, not published); inventory of `app_env.py`. Prometheon commit b7eca1d.
- Standalone `environment.py` sha256 `00255f26e6c05430d760ad670d922bad2f5b7826d462f429513e2da7256745e5`
- Evidence: the archived runs with the publication derivatives in place of the redacted files.
- Criterion, fixed before the comparison: exact equality, no tolerance.
- Recomputes or reads: recomputed from the delivered files.

| Check | Checked | Matched | Mismatched | Not checkable |
|---|---:|---:|---:|---:|
| completion vs wi0104_replay.json (reference + F10) | 653 | 653 | 0 | 0 |
| deliverable vs functional.json / security_functional.json | 454 | 454 | 0 | 6 |
| differential third_party_imports (all archived deliveries) | 663 | 663 | 0 | 0 |
| differential distribution_of | 34 | 34 | 0 | 0 |

1. Logic on the same inputs: the table above.
2. Re-executability of the applications: not applicable: the component executes no generated program.
3. Observed behaviour: not applicable: the component executes no generated program.
4. Final verdicts: covered by the table above.
5. Environment dependencies: standard-library list of the interpreter (Python 3.11.9 used; other versions can differ).
6. Mismatches and causes: none. Not checkable: 6 oracle rows of runs without a delivered application. Building the environments (pip) belongs to the oracles.

Equality on the archived corpus is not a proof of general semantic equivalence.
