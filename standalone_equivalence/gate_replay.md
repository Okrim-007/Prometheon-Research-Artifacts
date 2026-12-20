# Equivalence report: C6 gate replay

Date 15 Dec 2026. Python 3.11.9. Numbers: `equivalence.json` (`tools/check_equivalence.py`).

- Replaces: `governance_gate.py`, parts of `interrupt_stack.py` and `cli.py` (core, not published); `replay_governance_gate.py`. Prometheon commit b7eca1d.
- Standalone `gate_replay.py` sha256 `bcdff6ef657c96f1baa77ed7a5c44ac58cc675e84757d884fc90a053ac460ccf`
- Evidence: the archived runs with the publication derivatives in place of the redacted files.
- Criterion, fixed before the comparison: exact equality, no tolerance.
- Recomputes or reads: plans are rebuilt from archived artifacts; the decision is derived anew by ErgoAI 3.0 (2023-05-01).

| Check | Checked | Matched | Mismatched | Not checkable |
|---|---:|---:|---:|---:|
| error classes | 1 | 1 | 0 | 0 |
| initial plan per run (reference) | 400 | 400 | 0 | 0 |
| initial plan per run (F10) | 65 | 65 | 0 | 0 |
| fact file (comments aside) | 1 | 1 | 0 | 0 |
| gate decision per corpus (ErgoAI) | 3 | 3 | 0 | 0 |

1. Logic on the same inputs: the table above.
2. Re-executability of the applications: not applicable: the component executes no generated program.
3. Observed behaviour: not applicable: the component executes no generated program.
4. Final verdicts: covered by the table above.
5. Environment dependencies: ErgoAI 3.0; knowledge base of commit 6f1ff2d ("after", "taxonomy") and ae9bbe8 ("before").
6. Mismatches and causes: none. P3 is thereby FEASIBLE: the replay needs no core code. The comparison with the plan of the current code (`equals_current_plan`) needs the core and is not part of the component. Replay equivalence is not evidence of validated runtime governance.

Equality on the archived corpus is not a proof of general semantic equivalence.
