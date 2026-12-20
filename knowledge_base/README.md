# Knowledge bases (ErgoAI 3.0)

| File | Role |
|---|---|
| `prometheon_wi_full.ergo`, `prometheon_wi_status.ergo` | Work Item corpus: classes, facts, status |
| `prometheon_governance_rules.ergo`, `prometheon_meta.ergo` | governance rules; definitions and tests of the rules |
| `prometheon_governance_full.ergo` | validation of the corpus |
| `governance_rules_test.ergo` | seeded violations for the rules |
| `prometheon_verdicts.ergo`, `prometheon_verdict_authority.ergo`, `prometheon_verdict_facts.ergo` | defeasible verdicts, authority of their priorities, facts of the 660 runs |
| `prometheon_gate.ergo` | pre-execution gate; its facts are written by `standalone` (command `gate`) |
| `prometheon_demo.ergo` | demonstration of the recovery taxonomy |

Run one from this directory, with the `runergo` script of the ErgoAI installation:

```
runergo --noprompt --quietload -e "load{prometheon_verdicts}."
```

ErgoAI writes compiled files to `.ergo_aux_files/`. It does not notice a change in an included file: touch the file you load
after such a change. The Work Item documents are not published; their extracted facts are in the first two files.
