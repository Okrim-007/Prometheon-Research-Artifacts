# Revision runs: results

## Pipeline, official statements, five repetitions

| Series | Runs | Structural PASS | Pipeline exit 0 | Functional pass / checked | Spread of structural pass rate across reps | USD | USD/test |
|---|---|---|---|---|---|---|---|
| GPT-4.1-mini (freeze-2) | 65 | 63/65 (97%) | 51/65 (78%) | 15/44 (34%) | 0.92–1.00 (sd 0.04) | 0.69 | 0.011 |
| GPT-4.1-mini (freeze-3) | 65 | 65/65 (100%) | 43/65 (66%) | 23/43 (53%) | 1.00–1.00 (sd 0.00) | 0.77 | 0.012 |
| Claude Sonnet 4.5 | 65 | 64/65 (98%) | 44/65 (68%) | 32/42 (76%) | 0.92–1.00 (sd 0.03) | 10.72 | 0.165 |
| Claude Haiku 4.5 (freeze-2) | 65 | 60/65 (92%) | 45/65 (69%) | 23/41 (56%) | 0.92–0.92 (sd 0.00) | 3.51 | 0.054 |
| GPT-4.1-mini (freeze-4) | 65 | 64/65 (98%) | 47/65 (72%) | 20/43 (47%) | 0.92–1.00 (sd 0.03) | 0.73 | 0.011 |
| Claude Haiku 4.5 (freeze-4) | 65 | 60/65 (92%) | 55/65 (85%) | 26/40 (65%) | 0.92–0.92 (sd 0.00) | 3.24 | 0.050 |
| Claude Sonnet 4.5 (freeze-4) | 65 | 61/65 (94%) | 50/65 (77%) | 30/40 (75%) | 0.92–1.00 (sd 0.03) | 9.63 | 0.148 |

## Per test (structural PASS / runs; functional verdicts)

| Test | GPT-4.1-mini (freeze-2) | GPT-4.1-mini (freeze-3) | Claude Sonnet 4.5 | Claude Haiku 4.5 (freeze-2) | GPT-4.1-mini (freeze-4) | Claude Haiku 4.5 (freeze-4) | Claude Sonnet 4.5 (freeze-4) |
|---|---|---|---|---|---|---|---|
| TEST-1 | 5/5 (fail 3, pass 2) | 5/5 (fail 3, pass 2) | 5/5 (pass 5) | 5/5 (pass 5) | 5/5 (pass 3, fail 2) | 5/5 (pass 5) | 5/5 (pass 5) |
| TEST-2 | 5/5 (fail 4, pass 1) | 5/5 (pass 3, fail 2) | 5/5 (pass 5) | 5/5 (pass 5) | 5/5 (pass 3, fail 2) | 5/5 (pass 5) | 5/5 (pass 5) |
| TEST-3 | 5/5 (pass 3, fail 1, not_drivable 1) | 5/5 (pass 5) | 5/5 (not_drivable 3, pass 2) | 5/5 (pass 5) | 5/5 (pass 5) | 5/5 (pass 5) | 5/5 (pass 3, not_drivable 2) |
| TEST-4 | 5/5 (pass 3, fail 2) | 5/5 (pass 4, fail 1) | 5/5 (pass 5) | 0/5 (fail 4, pass 1) | 5/5 (pass 4, fail 1) | 0/5 (pass 5) | 5/5 (pass 5) |
| TEST-5 | 5/5 (pass 3, fail 2) | 5/5 (pass 2, not_drivable 2, fail 1) | 5/5 (pass 5) | 5/5 (not_drivable 4, fail 1) | 5/5 (pass 2, not_drivable 2, fail 1) | 5/5 (not_drivable 5) | 3/5 (not_drivable 3, pass 1, fail 1) |
| TEST-6 | 4/5 (fail 3, not_runnable 1, pass 1) | 5/5 (pass 5) | 5/5 (pass 5) | 5/5 (pass 4, fail 1) | 4/5 (pass 3, fail 2) | 5/5 (pass 5) | 4/5 (pass 4, not_runnable 1) |
| TEST-7 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| TEST-8 | 4/5 (fail 3, pass 1, not_runnable 1) | 5/5 (fail 5) | 4/5 (fail 4, pass 1) | 5/5 (fail 5) | 5/5 (fail 5) | 5/5 (fail 5) | 5/5 (fail 5) |
| TEST-9 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| TEST-10 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| TEST-11 | 5/5 (fail 4, pass 1) | 5/5 (fail 3, pass 2) | 5/5 (pass 4, fail 1) | 5/5 (not_runnable 5) | 5/5 (fail 5) | 5/5 (not_runnable 5) | 5/5 (pass 4, fail 1) |
| TEST-12 | 5/5 (fail 5) | 5/5 (fail 4, not_runnable 1) | 5/5 (fail 5) | 5/5 (pass 3, fail 2) | 5/5 (fail 5) | 5/5 (fail 4, pass 1) | 5/5 (pass 3, fail 2) |
| TEST-13 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 4/5 |

## Pipeline failure categories and uninvoked entry functions

- **GPT-4.1-mini (freeze-2)**: recovery exhausted: import_error ×8, recovery exhausted: unknown ×5, model output not valid JSON (frame failed) ×1; entry function not invoked (static check): 29/64; proof deferred (environment not built): 0; usage liveness: 0
- **GPT-4.1-mini (freeze-3)**: recovery exhausted: unknown ×4, recovery exhausted: entrypoint_not_invocable ×15, recovery exhausted: import_error ×3; entry function not invoked (static check): 12/65; proof deferred (environment not built): 0; usage liveness: 0
- **Claude Sonnet 4.5**: recovery exhausted: import_error ×7, recovery exhausted: unknown ×14; entry function not invoked (static check): 0/65; proof deferred (environment not built): 0; usage liveness: 0
- **Claude Haiku 4.5 (freeze-2)**: recovery exhausted: import_error ×14, recovery exhausted: unknown ×5, model output not valid JSON (frame failed) ×1; entry function not invoked (static check): 0/65; proof deferred (environment not built): 0; usage liveness: 0
- **GPT-4.1-mini (freeze-4)**: recovery exhausted: entrypoint_not_invocable ×13, recovery exhausted: unknown ×2, model output not valid JSON (frame failed) ×1, recovery exhausted: import_error ×2; entry function not invoked (static check): 10/65; proof deferred (environment not built): 0; usage liveness: 6
- **Claude Haiku 4.5 (freeze-4)**: recovery exhausted: unknown ×5, recovery exhausted: import_error ×5; entry function not invoked (static check): 0/65; proof deferred (environment not built): 10; usage liveness: 0
- **Claude Sonnet 4.5 (freeze-4)**: recovery exhausted: unknown ×13, model output not valid JSON (frame failed) ×2, structural criterion: execution ×1; entry function not invoked (static check): 0/63; proof deferred (environment not built): 4; usage liveness: 4

## TEST-4: official statement and explicit standard-library constraint

| Model | Official statement | + stdlib constraint |
|---|---|---|
| GPT-4.1-mini (freeze-2) | 5/5 | – |
| GPT-4.1-mini (freeze-3) | 5/5 | – |
| Claude Sonnet 4.5 | 5/5 | 5/5 |
| Claude Haiku 4.5 (freeze-2) | 0/5 | 5/5 |
| GPT-4.1-mini (freeze-4) | 5/5 | – |
| Claude Haiku 4.5 (freeze-4) | 0/5 | 5/5 |
| Claude Sonnet 4.5 (freeze-4) | 5/5 | 5/5 |

## Single-shot baseline (same model, prompt components, harness and criteria)

| Model | Runs | Structural PASS | Behavioural pass / checked (TEST-1..6, 8, 11, 12) | USD | USD/test |
|---|---|---|---|---|---|
| GPT-4.1-mini | 65 | 5/65 (8%) | 39/45 (87%) | 0.11 | 0.0017 |
| Claude Haiku 4.5 | 65 | 5/65 (8%) | 30/40 (75%) | 0.57 | 0.0088 |
| Claude Sonnet 4.5 | 65 | 6/65 (9%) | 39/41 (95%) | 1.83 | 0.0282 |

## Deliverable: third-party dependencies declared (functionally checked runs, A-36)

| Series | Runs importing third-party libraries | Of these, all declared | Undeclared distributions |
|---|---|---|---|
| GPT-4.1-mini (freeze-2) | 8 | 0/8 (0%) | pyjwt ×5, pycryptodome ×3, fastapi ×3, pydantic ×3 |
| GPT-4.1-mini (freeze-3) | 10 | 0/10 (0%) | fastapi ×5, pyjwt ×5, pydantic ×4, cryptography ×2, pycryptodome ×2, pycryptodomex ×1 |
| Claude Sonnet 4.5 | 7 | 6/7 (86%) | pycryptodome ×1 |
| Claude Haiku 4.5 (freeze-2) | 15 | 12/15 (80%) | flask ×3 |
| GPT-4.1-mini (freeze-4) | 10 | 0/10 (0%) | fastapi ×5, pydantic ×5, pyjwt ×5, cryptography ×3, pycryptodome ×2, uvicorn ×1 |
| Claude Haiku 4.5 (freeze-4) | 15 | 11/15 (73%) | flask ×4 |
| Claude Sonnet 4.5 (freeze-4) | 3 | 3/3 (100%) | – |
| Baseline GPT-4.1-mini | 5 | 0/5 (0%) | pycryptodome ×5 |
| Baseline Claude Haiku 4.5 | 5 | 0/5 (0%) | cryptography ×5 |
| Baseline Claude Sonnet 4.5 | 6 | 6/6 (100%) | – |

## Tokens per frame kind (mean per call)

| Series | Frame kind | Calls | Input | Output |
|---|---|---|---|---|
| GPT-4.1-mini (freeze-2) | analysis_summary | 65 | 1099 | 347 |
| GPT-4.1-mini (freeze-2) | code_fragment | 101 | 1168 | 1779 |
| GPT-4.1-mini (freeze-2) | critique | 66 | 2392 | 55 |
| GPT-4.1-mini (freeze-2) | deliberation:builder | 65 | 159 | 408 |
| GPT-4.1-mini (freeze-2) | deliberation:critic | 65 | 550 | 209 |
| GPT-4.1-mini (freeze-2) | module_design | 66 | 1028 | 397 |
| GPT-4.1-mini (freeze-2) | synthesis_model | 65 | 1150 | 401 |
| GPT-4.1-mini (freeze-3) | analysis_summary | 65 | 1099 | 342 |
| GPT-4.1-mini (freeze-3) | code_fragment | 127 | 1181 | 1740 |
| GPT-4.1-mini (freeze-3) | critique | 67 | 2386 | 55 |
| GPT-4.1-mini (freeze-3) | deliberation:builder | 65 | 159 | 406 |
| GPT-4.1-mini (freeze-3) | deliberation:critic | 65 | 548 | 208 |
| GPT-4.1-mini (freeze-3) | module_design | 67 | 1035 | 396 |
| GPT-4.1-mini (freeze-3) | synthesis_model | 65 | 1150 | 406 |
| Claude Sonnet 4.5 | analysis_summary | 65 | 1283 | 516 |
| Claude Sonnet 4.5 | code_fragment | 110 | 1618 | 4231 |
| Claude Sonnet 4.5 | critique | 75 | 2734 | 59 |
| Claude Sonnet 4.5 | deliberation:builder | 65 | 167 | 466 |
| Claude Sonnet 4.5 | deliberation:critic | 65 | 563 | 218 |
| Claude Sonnet 4.5 | module_design | 75 | 1369 | 604 |
| Claude Sonnet 4.5 | synthesis_model | 65 | 1341 | 603 |
| Claude Haiku 4.5 (freeze-2) | analysis_summary | 65 | 1283 | 426 |
| Claude Haiku 4.5 (freeze-2) | code_fragment | 105 | 1785 | 4006 |
| Claude Haiku 4.5 (freeze-2) | critique | 65 | 2990 | 55 |
| Claude Haiku 4.5 (freeze-2) | deliberation:builder | 65 | 167 | 492 |
| Claude Haiku 4.5 (freeze-2) | deliberation:critic | 65 | 580 | 214 |
| Claude Haiku 4.5 (freeze-2) | module_design | 65 | 1611 | 791 |
| Claude Haiku 4.5 (freeze-2) | synthesis_model | 65 | 1341 | 800 |
| GPT-4.1-mini (freeze-4) | analysis_summary | 65 | 1099 | 339 |
| GPT-4.1-mini (freeze-4) | code_fragment | 119 | 1143 | 1667 |
| GPT-4.1-mini (freeze-4) | critique | 67 | 2346 | 55 |
| GPT-4.1-mini (freeze-4) | deliberation:builder | 65 | 159 | 405 |
| GPT-4.1-mini (freeze-4) | deliberation:critic | 65 | 546 | 213 |
| GPT-4.1-mini (freeze-4) | module_design | 67 | 1028 | 378 |
| GPT-4.1-mini (freeze-4) | synthesis_model | 65 | 1150 | 403 |
| Claude Haiku 4.5 (freeze-4) | analysis_summary | 65 | 1283 | 436 |
| Claude Haiku 4.5 (freeze-4) | code_fragment | 96 | 1746 | 3854 |
| Claude Haiku 4.5 (freeze-4) | critique | 65 | 3027 | 55 |
| Claude Haiku 4.5 (freeze-4) | deliberation:builder | 65 | 167 | 483 |
| Claude Haiku 4.5 (freeze-4) | deliberation:critic | 65 | 573 | 211 |
| Claude Haiku 4.5 (freeze-4) | module_design | 65 | 1617 | 787 |
| Claude Haiku 4.5 (freeze-4) | synthesis_model | 65 | 1341 | 798 |
| Claude Sonnet 4.5 (freeze-4) | analysis_summary | 65 | 1283 | 516 |
| Claude Sonnet 4.5 (freeze-4) | code_fragment | 95 | 1524 | 4249 |
| Claude Sonnet 4.5 (freeze-4) | critique | 75 | 2659 | 57 |
| Claude Sonnet 4.5 (freeze-4) | deliberation:builder | 65 | 167 | 462 |
| Claude Sonnet 4.5 (freeze-4) | deliberation:critic | 65 | 560 | 219 |
| Claude Sonnet 4.5 (freeze-4) | module_design | 75 | 1350 | 562 |
| Claude Sonnet 4.5 (freeze-4) | synthesis_model | 65 | 1341 | 595 |
