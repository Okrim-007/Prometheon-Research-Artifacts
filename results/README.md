# Results as first computed

| Directory | Content | Paper |
|---|---|---|
| `analysis/` | series results, confidence intervals, Holm-adjusted tests, detection table, name defects | Sections 6 and 7 |
| `verdicts/` | output of the defeasible verdict rules for the 660 runs | Table 7 |
| `replays/` | replay of the pre-execution gate and of the delivery completion, in two parts: the runs before the last series, and Claude Sonnet 4.5 at freeze-4 | Sections 6.6 and 7.5 |
| `manual_validation/` | sample, ratings and report of the manual check of the oracles | Section 7.4 |
| `bounds_and_traces/` | bounds for runs no oracle can drive; frame sequence of every run | Sections 6.3 and 6.7 |
| `wfs_check/` | check for undefined answers of the knowledge bases | Section 4.2 |
| `bootstrap_bs4/` | per-check results of the bootstrap re-validation; the provider code stays private | Section 5.6.2 |
| `regression/` | records derived from the regression logs; the logs stay private | Section 7.5 |

In `wfs_check/WFS_RESULTS.json`, `public_raw_sha256` is the digest of the published log in `wfs_check/raw/`. The logs are derivatives: in each, one line
(`Current folder`) has a neutral path, and the answers are unchanged. Digests of unpublished files are left out.

In these records `PRIVATE_REPO_ROOT` and `PRIVATE_ARCHIVE` stand for local directories.
