# Equivalence report: C4 statistics

Date 15 Dec 2026. Python 3.11.9. Numbers: `equivalence.json` (`tools/check_equivalence.py`).

- Replaces: `stats.py` of the revision, `stats_b02.py`. Prometheon commit b7eca1d.
- Standalone `stats.py` sha256 `92454f5c884fa62c229c64ef875c4aeaa628b04348120be19ecf499932810a37`
- Evidence: the archived runs with the publication derivatives in place of the redacted files.
- Criterion, fixed before the comparison: exact equality, no tolerance.
- Recomputes or reads: recomputed; every count is derived from C3.

| Check | Checked | Matched | Mismatched | Not checkable |
|---|---:|---:|---:|---:|
| Wilson lines | 25 | 25 | 0 | 0 |
| Holm family of 18, line by line and in order | 18 | 18 | 0 | 0 |
| Holm family of 14, line by line and in order | 14 | 14 | 0 | 0 |

1. Logic on the same inputs: the table above.
2. Re-executability of the applications: not applicable: the component executes no generated program.
3. Observed behaviour: not applicable: the component executes no generated program.
4. Final verdicts: covered by the table above.
5. Environment dependencies: none (floating point; compared at the 4 printed decimals).
6. Mismatches and causes: none

Equality on the archived corpus is not a proof of general semantic equivalence.
