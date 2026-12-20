# Equivalence report: C3 analysis

Date 15 Dec 2026. Python 3.11.9. Numbers: `equivalence.json` (`tools/check_equivalence.py`).

- Replaces: `analyze.py`, `detection_table.py`. Prometheon commit b7eca1d.
- Standalone `analysis.py` sha256 `67ae77b69aac818865dfd804d1d9d28590291ccbebc666e56ef4c37709819487`
- Standalone `catalogue.py` sha256 `d312cf7c7f58ae65b76522010d283807951a0495922033467750a53f9c1910e1`
- Standalone `evidence.py` sha256 `4b8711454baccddc099c0001a9fdbef1ef11ca1bee75a054656cdaf007217490`
- Evidence: the archived runs with the publication derivatives in place of the redacted files.
- Criterion, fixed before the comparison: exact equality, no tolerance.
- Recomputes or reads: aggregates, failure categories and the invocation check are recomputed; structural status, exit codes and oracle outcomes are recorded observations.

| Check | Checked | Matched | Mismatched | Not checkable |
|---|---:|---:|---:|---:|
| results.json of B-02, every field (floats exact) | 156 | 156 | 0 | 0 |
| detection table | 9 | 9 | 0 | 0 |
| series table lines present in results.md | 7 | 7 | 0 | 0 |
| per-test table cells | 91 | 91 | 0 | 0 |

1. Logic on the same inputs: the table above.
2. Re-executability of the applications: not applicable: the component executes no generated program.
3. Observed behaviour: not applicable: the component executes no generated program.
4. Final verdicts: covered by the table above.
5. Environment dependencies: none beyond C1.
6. Mismatches and causes: none

Equality on the archived corpus is not a proof of general semantic equivalence.
