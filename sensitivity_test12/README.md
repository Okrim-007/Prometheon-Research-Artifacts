# TEST-12, Claude Sonnet 4.5 at freeze-4, run rep02: one disputed verdict

Recorded verdict: **fail**. It is unchanged, and every number in the paper uses it. This folder documents why it can be disputed and
what would change if it counted as a pass.

## What the statement requires

> Create a multi-user authentication system with JWT tokens, refresh token rotation, and token blacklisting.

It names no command. A command `logout` that blacklists the token satisfies it as well as one called `revoke`. Trying only `revoke` on
a command line is therefore an error of the oracle, not of the program. (For HTTP programs the same oracle accepts `logout`, `revoke`
and `blacklist`.)

## Two separate causes

1. **The program.** Its refresh tokens carry only whole seconds and no identifier. If a token is refreshed in the second in which it was
   issued, the new token is identical to the old one, and the old one stays usable. This is a real, narrow weakness of the program.
   It is what the recorded observation shows: `rotation=False, reuse_rejected=False`.
2. **The oracle.** It requests `revoke`; the program offers `logout`. The revocation was never requested, so the recorded
   `revocation=True` is a side effect of the first cause. With more time between the steps the oracle would still record a failure,
   now for this reason. The oracle therefore cannot give this program a pass at any speed.

## Difference between the oracle and the additional check

| | Oracle | `manual_check.py` |
|---|---|---|
| Time between login and refresh | not controlled; within one second in the recorded run | 1.2 s, and 0 s as a control |
| Revocation command | `revoke` (does not exist here) | `logout` |
| Tokens checked after revocation | refresh token, then access token | both |

Result (`MANUAL_CHECK.json`): with 1.2 s, all checks pass in 3 of 3 attempts; with 0 s, rotation and the rejection of reuse fail in
3 of 3, and revocation works. Whether the run "should" count as a pass depends on whether a refresh within one second of the login
matters. That is why it is treated as a sensitivity question and not as a correction.

No other failing TEST-12 verdict depends on the command name: the 25 driven TEST-12 runs were reviewed, and the one other program with
`logout` (the same model at freeze-2, rep04) fails an earlier check as well.

## Effect on the results if it counted as a pass

| Quantity | Recorded | Alternative |
|---|---|---|
| Series, functional passes | 30/40 = 75.0% [59.8, 85.8] | 31/40 = 77.5% [62.5, 87.7] |
| Range over the pipeline series (abstract, Sections 6.3, 6.10) | 34-76% | 34-78% |
| TEST-12 in this series (Table 6) | 3 of 5 | 4 of 5 |
| TEST-12 over the 35 pipeline runs | 7 | 8 |
| Bounds over 45 runs (Table 10) | 66.7-77.8% | 68.9-80.0% |
| Against the single-shot baseline (39/41), Fisher p | 0.013 | 0.026 |
| the same, Holm-adjusted over the 18 tests | 0.184 | 0.357 |
| Claude Sonnet 4.5 at freeze-2 against the baseline, Holm-adjusted | 0.335 | 0.357 |
| Against freeze-2 (32/42), Fisher p | 1 | 1 |
| Defects delivered with exit 0 and a valid proof (Section 6.5) | 9 of 10 | 8 of 9 |
| Agreement of the pipeline's signal (detection table) | 28/37 (76%) | 29/37 (78%) |
| Defeasible verdicts accepted / rejected / undecided | 430 / 229 / 1 | 431 / 228 / 1 |
| Structural passes overturned by behaviour | 132 | 131 |
| Critic `ok` on a program with a demonstrated defect | 141 | 140 |

Unchanged: all other tests and series; the same four of 18 comparisons significant after the correction; the direction of every
comparison; the uncorrected comparison with the baseline stays below 0.05.

`SENSITIVITY.json` lists every changed value and both families of tests in full.

## Repeat it

```
python sensitivity_test12/sensitivity.py out
python sensitivity_test12/manual_check.py evidence/runs/sonnet_official_x5_freeze4/rep02/TEST-12/generated_app <python 3.11>
```

The first command executes no generated program. The second runs this one in the sandbox of `standalone/`. The verdicts follow from
loading `facts_alternative.ergo` in place of `knowledge_base/prometheon_verdict_facts.ergo`.
