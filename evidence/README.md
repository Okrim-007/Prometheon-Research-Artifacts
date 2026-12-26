# Archived runs

`runs/<series>/rep<NN>/TEST-<n>/` holds one run:

| Path | Content |
|---|---|
| `result.json` | status, exit codes, tokens, cost, recorded execution |
| `artifacts/runtime/` | frames: requests, results, typed artifacts (analysis, synthesis, design, critique, code), stack snapshots, execution proof |
| `artifacts/`, `autonomy/` | deliberation, trace, audit record and planning record. `audit_manifest.json` covers the deliberation, the provider requests and responses, the trace and the critique, and is written only when a run completes (345 of the 465 pipeline and ablation runs). The digests of all published files are in `../MANIFEST.sha256` |
| `generated_app/` | the delivered program |

`deliberation.json` is a record. Its text is not passed to the frames: `work_plan.json` is built from the statement
without a model call.

Baseline runs make one model call and have no frames. Runs that stopped early have fewer files. `functional.json` and
`security_functional.json` hold the oracle outcomes of a series; files ending in `_before_A34-36.json` hold the outcomes of
an earlier version of the oracles, kept for the record.

The 660 runs of the paper are the rows of `../registry/runs.csv` with status `INCLUDED`. Series named `INVALID_*` and
`SUPERSEDED_*` are not part of them; the registry gives the reason. `runs_not_published/` states why two series were
interrupted by provider limits; they appear in the registry only.

Series labels are historical. `../provenance/FREEZE_LABELS.csv` maps the pipeline labels of the paper to commits.

## Changes against the archive

| Files of archived runs | Number |
|---|---:|
| byte-identical | 25,468 |
| redacted prompt template or traceback | 2,741 |
| redacted repository listing | 473 |
| redacted repository listing and neutral local paths | 946 |
| neutral local paths | 4,179 |
| neutral project name | 946 |

Left out: 1,971 bytecode caches, and 3 files in which a delivered program stored a random key of its own when it was
tested (`sonnet_official_x5_freeze4/rep01/TEST-12/generated_app/.secret_key`, `sonnet_official_x5_freeze4/rep03/TEST-12/generated_app/data/.jwt_secret`, `sonnet_official_x5_freeze4/rep05/TEST-12/generated_app/.jwt_secret`). They are not part of the deliveries.

`PRIVATE_REPO_ROOT` stands for the local directory in which the runs were made, `PROMETHEON_PROJECT` for the internal name of the project (`../redaction/README.md`).
