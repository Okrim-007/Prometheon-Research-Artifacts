# Equivalence report: C10 security oracles

Date 15 Dec 2026. Python 3.11.9.

- Origin: the original instrument, separated from the implementation: paths and settings are parameters. It can be executed on its own; it is not an independent implementation, and an error of the original design would be present here too.
- Standalone `security.py` sha256 `66bac0a03576236f181d576c80e8f3b4e726b0107477329c6453434fcb91b755`
- Standalone `app_env.py` sha256 `1765166275152729073e868fef225db491691ab4999e15bb7f24eb344955d5b2`
- Standalone `sandbox_env.py` sha256 `9629e05aafe580e3902729ac25babd499bd72def946d418d598260093126b255`
- Criterion, fixed before the comparison: exact equality, no tolerance. Nothing was tuned; recorded outcomes are unchanged.

1. Logic on the same inputs (no program executed):

| Check | Checked | Matched | Mismatched |
|---|---:|---:|---:|
| C10 differential tokens_from | 1,520 | 1,520 | 0 |
| C10 differential rejected | 1,734 | 1,734 | 0 |
| C10 differential http_routes and route_prefixes | 653 | 653 | 0 |
| C10 differential build_args | 585 | 585 | 0 |

The plaintext of the encryption check was changed from one arbitrary constant to another of the same length.

Points 2 to 6 describe the execution under the conditions of the original evaluation, before the sandbox was added. The execution inside the sandbox, with the published files, is in `isolation.md`.

2. Re-executability: all 100 archived rows of this oracle were executed again; 0 rows could not be compared.
3. Observed behaviour: the one-line observation is identical in 99 of 100 rows.
4. Final verdicts: 100 of 100 equal; deliverable verdict 100 of 100.
5. Environment dependencies: inventory equal in 100 of 100 rows. Windows 11, Python 3.11.9; cached application environments of the original evaluation, so library versions are those of the archived results. A rebuild from the package index can give other versions and was not tested. No other platform was tested.
6. Differences (0 of them in a verdict):

- `sonnet_official_x5_freeze4/rep02/TEST-12`, field `detail`: recorded `issue=True, access=True, rotation=False, reuse_rejected=False, revocation=True`; now `issue=True, access=True, rotation=False, reuse_rejected=False, revocation=False`. Cause, established by a trace of the check. (a) Refresh tokens of this program carry only whole seconds and no identifier, so two tokens issued within one second are equal; rotation, reuse and revocation then depend on when the steps fall. (b) The oracle calls a command `revoke`; this program names it `logout`, so the revocation was never requested and the recorded `revocation=True` is a by-product of (a). The verdict is `fail` at every timing. Driven by hand with its own `logout` command and more than one second between the steps, the program rotates, rejects reuse and rejects revoked tokens. The recorded `fail` is therefore disputed, for two separate reasons: (a) is a real, narrow weakness of the program, (b) is an error of the oracle (`sensitivity_test12/README.md`; this replaces an earlier reading that named the oracle alone). It is kept, as all recorded outcomes are; among the failing TEST-12 programs driven through a command line, no other verdict depends on this limitation.

Equality on the archived corpus is not a proof of general semantic equivalence.
