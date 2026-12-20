# Equivalence report: C5 verdict facts

Date 15 Dec 2026. Python 3.11.9. Numbers: `equivalence.json` (`tools/check_equivalence.py`).

- Replaces: `extract_verdict_facts.py`. Prometheon commit b7eca1d.
- Standalone `verdict_facts.py` sha256 `5ac4e5ef689153a1857ff236021d990376ba7391f512a9c20df0e71417ed0de7`
- Evidence: the archived runs with the publication derivatives in place of the redacted files.
- Criterion, fixed before the comparison: exact equality, no tolerance.
- Recomputes or reads: the uninvoked fact is recomputed; the other facts are transcribed from recorded observations.

| Check | Checked | Matched | Mismatched | Not checkable |
|---|---:|---:|---:|---:|
| rows of verdict_facts.json | 660 | 660 | 0 | 0 |
| fact file text (input of the verdict knowledge base) | 1 | 1 | 0 | 0 |

1. Logic on the same inputs: the table above.
2. Re-executability of the applications: not applicable: the component executes no generated program.
3. Observed behaviour: not applicable: the component executes no generated program.
4. Final verdicts: covered by the table above.
5. Environment dependencies: none.
6. Mismatches and causes: none. The fact file is text-identical to the input of the B-02 verdict derivation, so the ErgoAI derivation was not repeated.

Equality on the archived corpus is not a proof of general semantic equivalence.
