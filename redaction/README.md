# Redactions

Originals stay unchanged in a private archive. Every other archived file is byte-identical to the original.

| Transformation | Files | Replaced | Record |
|---|---|---|---|
| T-DP2 | frame requests `llm_action_request_NNNN.json` | the three prompt template fields, and the same texts inside `rendered_prompt` | `PROMPT_REDACTIONS.csv`, `PROMPT_TEMPLATES.csv` |
| T-P5 | `result.json` of 7 runs | the part of a traceback that shows implementation code and its variables | `TRACEBACK_REDACTIONS.csv` |
| T-PATH-1 | some files of the two rows above | the root of the private repository, by `PRIVATE_REPO_ROOT` | `DERIVATIVES.csv` |
| T-GIT-1 | `work_plan.json`, `repo_state.json` of the planning record | the value of `git_status_porcelain`: a listing of files in the private repository, unrelated to the run | `GIT_STATUS_REDACTIONS.csv` |
| T-PATH-2 | `security_functional*.json` of some series | local directories and an account name in error texts, by `PRIVATE_REPO_ROOT`, `PRIVATE_ARCHIVE` and `USER` | `PATH_REDACTIONS.csv` |
| T-PATH-3 | 5,114 JSON records of the runs (results, plans, audit and execution records) | the root of the private repository, by `PRIVATE_REPO_ROOT`; the rest of each path is kept | `LOCAL_PATH_REDACTIONS.csv` |
| T-NAME-1 | 946 `plan.json` of the planning record | the internal name of the project (`project_id` and one description), by `PROMETHEON_PROJECT` | `PROJECT_NAME_REDACTIONS.csv` |

Consequences:

- T-PATH-3 and T-NAME-1 change no value that an analysis uses: the instruments give the published results from the redacted files. It has a price. Manifests inside the runs
  hold the digests of the originals, so a link that ends in such a file can no longer be checked by its digest. Of the 8,585 links, 4,953 can be checked and 3,632 end in a
  redacted file (T-GIT-1, T-PATH-3 or T-NAME-1). The same holds for other digests of these files that a run recorded.
- The request statement, earlier artifacts and all settings in a frame request are kept. The records show which template
  served which frame, and that it did not change between runs.
- `sha256_manifest.json` of the planning record still holds the digest of the original `repo_state.json` (T-GIT-1), so that link
  fails a digest check too. `verify_repository.py` counts all these links separately. No result of the paper uses them.

## Keyed tags

Redacted prompt and traceback passages carry a tag `hmac-sha256:K2:<domain>:<64 hex digits>`:

    message = "PRM-HMAC/1" || 0x00 || domain || 0x00 || payload
    tag     = HMAC-SHA256(key, message)

| Domain | Payload: the raw bytes of |
|---|---|
| `template-text` | one prompt template, as stored in the request file |
| `request-file` | a whole original request file |
| `traceback-span` | the replaced part of a traceback, as stored |
| `regression-log` | a whole regression log |
| `provider-source` | a whole source file of the bootstrapped provider |

`0x00` is one zero byte. No normalisation is applied. The key is private and has the identifier `PRM-PUB-HMAC-K2`.
`HMAC_TEST_VECTORS.json` uses a public test key, so that an implementation of the format can be tested.

A tag cannot be recomputed without the key and the original. Equal tags within a domain show that the same original bytes
occur in several places. A tag does not prove what an unpublished text says or that it was used.
