# Equivalence report: C1 entrypoint

Date 15 Dec 2026. Python 3.11.9. Numbers: `equivalence.json` (`tools/check_equivalence.py`).

- Replaces: `entrypoint_validator.py` (core module, WI-METHOD-0097 and 0101; not published). Prometheon commit b7eca1d.
- Standalone `entrypoint.py` sha256 `16c6d4845101776b516e5a98d7be842fe4d82603fe4b9370f8856180e81a091b`
- Evidence: the archived runs with the publication derivatives in place of the redacted files.
- Criterion, fixed before the comparison: exact equality, no tolerance.
- Recomputes or reads: recomputed from the delivered code.

| Check | Checked | Matched | Mismatched | Not checkable |
|---|---:|---:|---:|---:|
| recorded entrypoint_validation.json | 258 | 251 | 7 | 0 |
| recorded files vs current original validator (same 258) | 258 | 258 | 0 | 0 |
| differing records vs original validator before WI-0101 | 7 | 7 | 0 | 0 |
| differential parse_entrypoint | 2934 | 2934 | 0 | 0 |
| differential check_invocation (1996 distinct modules) | 13248 | 13248 | 0 | 0 |

1. Logic on the same inputs: the table above.
2. Re-executability of the applications: not applicable: the component executes no generated program.
3. Observed behaviour: not applicable: the component executes no generated program.
4. Final verdicts: covered by the table above.
5. Environment dependencies: reason texts of unparsable modules come from the interpreter (Python 3.11 used).
6. Mismatches and causes: 7 recorded files differ. ESTABLISHED cause: they were written at freeze-3 and freeze-4 by the validator before WI-METHOD-0101, which could not read a dotted entry point. That version (commit 33674f2) reproduces all 7 records, and the current original agrees with the standalone component on all 258. The manuscript already reports these 7 runs (Section 6.6: "In 7 of them it misread a dotted entrypoint"); the recorded files are not changed.

Equality on the archived corpus is not a proof of general semantic equivalence.
