# Equivalence report: C7 name defects

Date 15 Dec 2026. Python 3.11.9. Numbers: `equivalence.json` (`tools/check_equivalence.py`).

- Replaces: `name_defects.py` of the revision (adapted: paths and series are parameters; the logic is unchanged). Prometheon commit b7eca1d.
- Standalone `name_defects.py` sha256 `7d0b113623a70fd008e0b029ba9a1b42ffbe114797dc71a721274e5ae1aa506a`
- Evidence: the archived runs with the publication derivatives in place of the redacted files.
- Criterion, fixed before the comparison: exact equality, no tolerance.
- Recomputes or reads: recomputed from the delivered code.

| Check | Checked | Matched | Mismatched | Not checkable |
|---|---:|---:|---:|---:|
| rows of name_defects.json | 660 | 660 | 0 | 0 |

1. Logic on the same inputs: the table above.
2. Re-executability of the applications: not applicable: the component executes no generated program.
3. Observed behaviour: not applicable: the component executes no generated program.
4. Final verdicts: covered by the table above.
5. Environment dependencies: standard library of Python 3.11.9; external names need the virtual environments (not published).
6. Mismatches and causes: none. The logic is the same code, so this agreement shows a correct port, not an independent re-implementation.

Equality on the archived corpus is not a proof of general semantic equivalence.
