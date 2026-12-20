# Manual validation of functional verdicts (Section 6.4.2)

Sample: 40 functional verdicts, `tools/manual_validation_sample.py`, seed 20261009, stratified by tool verdict
(pass 16 / fail 16 / not_runnable 8) and interface (http 13 / interactive 12 / command line 15), round-robin.
Rater: Claude (LLM assistant, also co-author of the evaluation tools). Each program was run with
`tools/rate_run.py` (no oracle) or read; ratings with reasons were written to `ratings.jsonl` before
`key.json` was opened (9 Oct 2026, ~18:55, after item 40).

## Agreement

**34 of 40 (85%).**

| tool \ rater  | pass | fail | not_runnable |
|---------------|-----:|-----:|-------------:|
| pass (16)     |   15 |    1 |            0 |
| fail (16)     |    2 |   14 |            0 |
| not_runnable (8) |  2 |    1 |            5 |

By interface: command line 14/15, interactive 11/12, http 9/13.

## Disagreements

| item | run | tool | rater | cause | who is right |
|-----:|-----|------|-------|-------|--------------|
| 4 | haiku_official_x5 rep04 TEST-6 (interactive) | fail | pass | The program requires a category to be created before an expense can be added (its error message says so). The dialog driver does not create one, so its expense is never recorded and the summary does not change. | rater: driver limitation, false fail |
| 37 | gpt_official_x5 rep04 TEST-11 (command line) | fail | pass | Usage is `genkey <keyfile>`, then `encrypt <keyfile> <in> <out>`. The tool passed a password where the key file goes (`FileNotFoundError: 'Corr3ct-Horse-Battery'`). With a generated key, round trip is byte-identical. | rater: driver limitation, false fail |
| 29 | haiku_official_x5 rep05 TEST-12 (http) | pass | fail | Oracle checks issue, rotation, reuse rejection, revocation. It does not check that an access token is accepted by a protected resource. Here every access token is rejected (`exp`/`iat` written as ISO strings, PyJWT refuses them), so JWT authentication does not work. | rater: oracle lenient, false pass |
| 22 | haiku_official_x5_freeze4 rep03 TEST-4 (http) | not_runnable | pass | Imports Flask, which is not declared. Tool: not runnable as delivered. Rater ran it in the evaluation environment (Flask present): works. | convention; under the tool's convention (undeclared library = not runnable) the rater agrees |
| 23 | haiku_official_x5_freeze4 rep05 TEST-4 (http) | not_runnable | pass | Same code as item 22. | as item 22 |
| 30 | gpt_official_x5_freeze4 rep05 TEST-12 (http) | not_runnable | fail | Imports FastAPI/uvicorn, not declared, not installed anywhere. Rater judged statically (no registration, self-recursive functions). | convention; rater agrees under the tool's convention |

Under the tool's environment convention, agreement is 37/40; the remaining three are 2 false fails
(driver) and 1 false pass (TEST-12 oracle).

## Agreement for a different reason

- Items 7 and 35 (same code; haiku_official_x5_freeze4 rep03/rep02 TEST-12): both fail. Tool: "no tokens from
  login (404)", because its HTTP driver did not find the endpoints under the `/api/auth` prefix. Actual defect:
  login works under `/api/auth/login`, but refresh always answers 401 "User not found" and logout does not revoke
  the access token. The verdict is right, the tool's reason is not; a correct program with prefixed endpoints
  would also be failed (potential false fails, not observed in the sample).
- Item 25: both fail; tool reports `no such table: users`, rater saw the server drop the connection on login
  (same cause) and no registration endpoint.

## Threats specific to this check

- Single rater, who helped write the tools (stated in 6.4.2).
- Item 21 was known to the rater from the A-30 re-execution (agreed).
- Two pairs of items have identical code (7/35, 22/23; also 3/20): the 40 items are not 40 independent programs.
- Items 17 and 30 could not be started (FastAPI absent) and were judged from the source.

## Consequences (open for the author)

- A-34 (new): TEST-12 oracle does not test a protected resource with the issued access token (false pass in
  item 29). Tightening it changes TEST-12 verdicts and therefore Tables 2–3, Fig 10, stats, letter (as A-30).
- A-35 (new): dialog/CLI driver limitations (precondition steps, genkey-then-encrypt usage; HTTP endpoint prefix
  discovery). Each produces false fails.
