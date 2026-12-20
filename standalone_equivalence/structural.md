# Equivalence report: C8 structural criterion

Date 15 Dec 2026. Python 3.11.9.

- Origin: rewritten from the test runner of the original evaluation.
- Standalone `structural.py` sha256 `8c80e4649b5e32b8889b93d0c2eacdcda80ffa4a77897114f4acaf19ad8f4445`
- Criterion, fixed before the comparison: exact equality, no tolerance. Nothing was tuned; recorded outcomes are unchanged.

1. Logic on the same inputs:

| Check | Checked | Matched | Mismatched |
|---|---:|---:|---:|
| C8 structural verdict, recomputed (recorded execution and recorded file count) | 660 | 660 | 0 |
| C8 static reason | 660 | 660 | 0 |
| C8 file count on the archived delivery against the recorded count | 653 | 424 | 229 |
| C8 differential find_entry_point | 653 | 653 | 0 |
| C8 differential has_persistence_code | 653 | 653 | 0 |

2. Re-executability: the verdicts are recomputed from the recorded execution. The programs were not started again for this criterion.
3. Observed behaviour: recorded, not observed again.
4. Final verdicts: 660 of 660 equal.
5. Environment dependencies: none for the verdict; the execution record depends on the host of the original run.
6. Differences: in 229 of 653 deliveries the archive holds more files than were counted. Cause, established: the count was taken before the program ran, and running it wrote files (bytecode, databases, logs). With the count of the archive instead of the recorded one, no structural verdict changes.

Equality on the archived corpus is not a proof of general semantic equivalence.
