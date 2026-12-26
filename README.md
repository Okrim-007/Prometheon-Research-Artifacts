# Prometheon research artifacts

Research artifacts, knowledge bases, evaluation tools, and reproducibility materials accompanying the Prometheon research
article:

> M. Čubrilo, *Prometheon: LLM-Driven Application Generation under Logic-Based Methodological Governance with Verifiable
> Artifact Chains*, 2026. [arXiv:2612.35537](https://arxiv.org/abs/2612.35537)

This repository lets you inspect the archived runs behind the paper and recompute the results that rest on published files.
The bootstrap re-validation and the regression runs are not among them: their originals are private, and only derived records are here.
It is not a distribution of Prometheon: the implementation is proprietary, and the generation itself cannot be repeated from here.

## Contents

| Directory | Content |
|---|---|
| `evidence/` | Archived runs: artifact chains, generated programs, check results ([how to read them](evidence/README.md)) |
| `registry/` | `runs.csv`: one row for every recorded execution (767); `critic_eval.csv`: the trials of the critic evaluation |
| `tests/` | The 13 test statements with their structural criteria |
| `knowledge_base/` | ErgoAI knowledge bases of Appendix A ([how to run them](knowledge_base/README.md)) |
| `results/` | Results reported in the paper, as first computed ([list](results/README.md)) |
| `standalone/` | Instruments that recompute the results without the Prometheon implementation |
| `standalone_equivalence/` | Evidence that these instruments agree with the original ones |
| `sensitivity_test12/` | One disputed verdict and what would change with it ([description](sensitivity_test12/README.md)) |
| `redaction/` | What was redacted, how, and what can still be checked ([description](redaction/README.md)) |
| `provenance/` | Pipeline labels used in the paper and the commits they stand for |

`COMPONENTS.csv` gives size, digest, origin and licence per component. `MANIFEST.sha256` covers every file except
itself.

## Recompute the results

Python 3.11, standard library only. From the directory `standalone/`:

```
python -m prometheon_eval analysis   --runs ../evidence/runs --out ../out
python -m prometheon_eval facts      --runs ../evidence/runs --out ../out
python -m prometheon_eval structural --runs ../evidence/runs --suite ../tests/prometheon_tests.json --out ../out
python -m prometheon_eval delivery   --runs ../evidence/runs --out ../out
python -m prometheon_eval gate       --runs ../evidence/runs --kb ../knowledge_base --out ../out
```

`gate` also needs ErgoAI 3.0. `out/results.json` and `out/statistics.txt` correspond to `results/analysis/`, and
`out/prometheon_verdict_facts.ergo` is the fact file in `knowledge_base/`.

Check the integrity of the repository and of the artifact chains:

```
python verify_repository.py
```

**The programs under `evidence/runs/*/rep*/TEST-*/generated_app` were written by language models and have not been
reviewed. Some are defective or insecure; one calls a paid model service with the API key it finds in the environment.** Do not start
them directly. `prometheon_eval.oracles` executes them under a guard that withholds credentials and refuses outside connections and access
to your files. The guard is a second line of defence against accidents, not a guarantee and not a barrier against hostile code. Use a
disposable virtual machine as well (see `standalone/README.md`). Nothing above needs this: the analyses execute no generated program.

## What can be checked, and what cannot

- **Verifiable:** the reported numbers against the archived runs, and the integrity of the chains where files are
  byte-identical to the archive.
- **Repeatable:** the analyses, with the instruments in `standalone/`. Three of them replace parts of the implementation
  and were written from its documented behaviour. The oracles are the original instruments, separated from the
  implementation; they are not an independent implementation.
- **Not verifiable here:** the content of redacted passages, and chain links that end in a redacted file.
- **Not reproducible:** the generation. The models are not deterministic, the dated model versions were not recorded, and
  one of the models has been retired.
- The replay of the pre-execution gate is a retrospective check of archived plans. No run was generated with the gate
  active.

## Use with Git

Digests depend on exact bytes: `.gitattributes` switches off line-ending conversion. Some paths are long; on Windows use
`git config core.longpaths true`.

## Versions

- 1.0.1: documentation only. `evidence/README.md` states what the audit manifests cover and that the deliberation is a record;
  link to the paper added. Data, instruments and results are those of 1.0.0.
- 1.0.0: first public release.

## Licences and citation

Code, knowledge bases and generated programs: Apache License 2.0. Data, results and documentation: CC BY 4.0. Details:
[LICENSE.md](LICENSE.md), [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md). Citation: [CITATION.cff](CITATION.cff).
