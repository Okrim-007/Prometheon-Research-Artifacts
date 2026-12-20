# Name defects in the delivered programs (A-62)

Static census over the archived deliveries of the 595 evaluation runs (`tools/name_defects.py`). A run counts once per kind. Lower bound: attributes of objects and names built at run time are not checked.

| Series | Runs | Delivered | Mean files | Any name defect | cross-file | local import | stdlib | external | undefined | syntax |
|---|---|---|---|---|---|---|---|---|---|---|
| GPT-4.1-mini (freeze-2) | 65 | 64 | 4.4 | 4 | 2 | 0 | 0 | 0 | 2 | 0 |
| GPT-4.1-mini (freeze-3) | 65 | 65 | 4.4 | 1 | 0 | 0 | 0 | 0 | 1 | 0 |
| Claude Sonnet 4.5 | 65 | 65 | 5.6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Claude Haiku 4.5 (freeze-2) | 65 | 65 | 7.0 | 5 | 0 | 0 | 0 | 5 | 0 | 0 |
| GPT-4.1-mini (freeze-4) | 65 | 65 | 4.2 | 3 | 0 | 0 | 0 | 0 | 2 | 1 |
| Claude Haiku 4.5 (freeze-4) | 65 | 65 | 7.0 | 5 | 0 | 0 | 0 | 5 | 1 | 0 |
| Claude Sonnet 4.5 (freeze-4) | 65 | 63 | 5.2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| TEST-4 ablation | 10 | 10 | 3.8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Baseline GPT-4.1-mini | 65 | 61 | 1.0 | 2 | 0 | 0 | 0 | 0 | 0 | 2 |
| Baseline Claude Sonnet 4.5 | 65 | 65 | 1.0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Baseline Claude Haiku 4.5 | 65 | 65 | 1.0 | 5 | 0 | 0 | 0 | 5 | 0 | 0 |

## Functional outcome by presence of a name defect

| Group | Runs checked | with name defect: pass / not pass | without: pass / not pass |
|---|---|---|---|
| Pipeline (all series and ablation) | 303 | 0 / 17 | 178 / 108 |
| Baseline | 126 | 0 / 5 | 108 / 13 |

## Every defect

| Series | Run | Kind | File | Name | What | Functional |
|---|---|---|---|---|---|---|
| GPT-4.1-mini (freeze-2) | rep01/TEST-12 | cross-file | `src\auth.py` | `store_blacklisted_token` | defined in src\persistence.py, not imported | fail |
| GPT-4.1-mini (freeze-2) | rep02/TEST-2 | undefined | `src\persistence\task_repository.py` | `datetime` | standard-library name not imported | fail |
| GPT-4.1-mini (freeze-2) | rep03/TEST-6 | undefined | `src\data_access.py` | `date` | standard-library name not imported | fail |
| GPT-4.1-mini (freeze-2) | rep04/TEST-8 | cross-file | `src\ui.py` | `ReasoningRequest` | defined in src\entities.py, not imported | not_runnable |
| GPT-4.1-mini (freeze-3) | rep03/TEST-2 | undefined | `src\persistence.py` | `datetime` | standard-library name not imported | fail |
| Claude Haiku 4.5 (freeze-2) | rep01/TEST-11 | external | `src\crypto.py` | `cryptography.hazmat.primitives.kdf.pbkdf2.PBKDF2` | missing name | not_runnable |
| Claude Haiku 4.5 (freeze-2) | rep02/TEST-11 | external | `src\crypto.py` | `cryptography.hazmat.primitives.kdf.pbkdf2.PBKDF2` | missing name | not_runnable |
| Claude Haiku 4.5 (freeze-2) | rep03/TEST-11 | external | `src\crypto.py` | `cryptography.hazmat.primitives.kdf.pbkdf2.PBKDF2` | missing name | not_runnable |
| Claude Haiku 4.5 (freeze-2) | rep04/TEST-11 | external | `src\crypto.py` | `cryptography.hazmat.primitives.kdf.pbkdf2.PBKDF2` | missing name | not_runnable |
| Claude Haiku 4.5 (freeze-2) | rep05/TEST-11 | external | `src\crypto.py` | `cryptography.hazmat.primitives.kdf.pbkdf2.PBKDF2` | missing name | not_runnable |
| GPT-4.1-mini (freeze-4) | rep01/TEST-10 | undefined | `src\database.py` | `float_to_bytes` | defined nowhere in the delivery | – |
| GPT-4.1-mini (freeze-4) | rep01/TEST-6 | syntax | `src\cli.py` | `-` | does not parse | fail |
| GPT-4.1-mini (freeze-4) | rep05/TEST-2 | undefined | `src\persistence.py` | `datetime` | standard-library name not imported | fail |
| Claude Haiku 4.5 (freeze-4) | rep01/TEST-11 | external | `src\crypto.py` | `cryptography.hazmat.primitives.kdf.pbkdf2.PBKDF2` | missing name | not_runnable |
| Claude Haiku 4.5 (freeze-4) | rep02/TEST-11 | external | `src\crypto.py` | `cryptography.hazmat.primitives.kdf.pbkdf2.PBKDF2` | missing name | not_runnable |
| Claude Haiku 4.5 (freeze-4) | rep03/TEST-11 | external | `src\crypto.py` | `cryptography.hazmat.primitives.kdf.pbkdf2.PBKDF2` | missing name | not_runnable |
| Claude Haiku 4.5 (freeze-4) | rep04/TEST-11 | undefined | `src\encryption_service.py` | `Path` | standard-library name not imported | not_runnable |
| Claude Haiku 4.5 (freeze-4) | rep04/TEST-11 | external | `src\crypto.py` | `cryptography.hazmat.primitives.kdf.pbkdf2.PBKDF2` | missing name | not_runnable |
| Claude Haiku 4.5 (freeze-4) | rep05/TEST-11 | external | `src\crypto.py` | `cryptography.hazmat.primitives.kdf.pbkdf2.PBKDF2` | missing name | not_runnable |
| Baseline GPT-4.1-mini | rep01/TEST-10 | syntax | `src\main.py` | `-` | does not parse | – |
| Baseline GPT-4.1-mini | rep03/TEST-10 | syntax | `src\main.py` | `-` | does not parse | – |
| Baseline Claude Haiku 4.5 | rep01/TEST-11 | external | `src\main.py` | `cryptography.hazmat.primitives.kdf.pbkdf2.PBKDF2` | missing name | not_runnable |
| Baseline Claude Haiku 4.5 | rep02/TEST-11 | external | `src\main.py` | `cryptography.hazmat.primitives.kdf.pbkdf2.PBKDF2` | missing name | not_runnable |
| Baseline Claude Haiku 4.5 | rep03/TEST-11 | external | `src\main.py` | `cryptography.hazmat.primitives.kdf.pbkdf2.PBKDF2` | missing name | not_runnable |
| Baseline Claude Haiku 4.5 | rep04/TEST-11 | external | `src\main.py` | `cryptography.hazmat.primitives.kdf.pbkdf2.PBKDF2` | missing name | not_runnable |
| Baseline Claude Haiku 4.5 | rep05/TEST-11 | external | `src\main.py` | `cryptography.hazmat.primitives.kdf.pbkdf2.PBKDF2` | missing name | not_runnable |
