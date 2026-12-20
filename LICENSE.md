# Licences

| Material | Licence |
|---|---|
| Python code (`standalone/`, `verify_repository.py`, `sensitivity_test12/*.py`), including the functional and security oracles | Apache License 2.0 |
| ErgoAI knowledge bases (`knowledge_base/*.ergo`, `results/wfs_check/controls/*.ergo`, `sensitivity_test12/*.ergo`), facts and rules together | Apache License 2.0 |
| Generated programs (every `generated_app/` below `evidence/runs/`), to the extent of the author's rights | Apache License 2.0 |
| Everything else: experimental data, artifact chains, registry, tests, results, redaction records, documentation | CC BY 4.0 |

Copyright 2026 Mirko Čubrilo. Texts: `LICENSE` (Apache License 2.0) and `LICENSES/CC-BY-4.0.txt`.
`LICENSE_REGISTER.csv` gives the licence per path pattern; the first matching row applies. The archived files themselves carry no
licence header, because they are evidence and were not changed for this purpose.

## Generated programs and model output

The programs and many artifacts in the chains are output of models of OpenAI and Anthropic, requested by the author through their
programming interfaces. Both providers assign their rights in the output, if any, to the customer (OpenAI Services Agreement,
effective 1 January 2026, Section 4.1; Anthropic Commercial Terms of Service, effective 17 June 2025, Section B; read on 15 December
2026). How far copyright exists in such output differs between jurisdictions. The licence covers the rights the author has, and no more.
The terms of both providers restrict their customers in building competing models; readers who are customers should check their own terms.
The code was generated automatically and was not compared with third-party code.

The copies of generated code inside the artifact chains (for example `code_fragment.json`) are data under CC BY 4.0; the same code in
`generated_app/` is under the Apache License 2.0, and may be used under it wherever it is quoted.

## Third-party software

None is included: see `THIRD_PARTY_NOTICES.md`.

## Not covered

No licence is granted for the Prometheon implementation, its prompt templates or its Work Item documents. They are not in this
repository. The text of the paper is not covered either. There are no Lean files in this repository.
