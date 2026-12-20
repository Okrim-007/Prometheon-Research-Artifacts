# Standalone evaluation layer: contracts and algorithms

Notation: *run directory* = `<runs>/<label>/rep<NN>/<TEST-n>/`. All components only read the evidence.
"Recorded" marks an observation taken from the archive; everything else is recomputed.

## C1 `entrypoint` - is the declared entry point invoked?
- Input: the declared entry point (text), the delivered files (path -> source), optionally a function name.
- Output: (module, function or none); (invoked: yes/no, reason). Not applicable when there is no code fragment, the
  entry module is not among the delivered files, or it is not a Python file.
- Algorithm: accepted notations are `a/b.py:f`, `a/b.py::f`, `a/b.py`, `a.b.f`, `a.b`; a dotted name is resolved against
  the delivered files, the whole name first, then its parent with the last part as the function. The module is parsed.
  Active statements are the top-level `if __name__ == "__main__"` blocks and the top-level call statements. With a
  function: invoked if an active statement contains a call to that name (plain or attribute). Without: invoked if there
  is an active statement. A module that does not parse is not invoked.
- Limits: static; a call that is never reached, or made through another name, is not distinguished.

## C2 `environment` - third-party dependencies of a delivery
- Input: the delivered application tree; the code fragment (notes, usage, run command) if there is one.
- Output: (a) deliverable verdict: required distributions, undeclared ones, `declares_dependencies` or
  `undeclared_dependencies`; (b) completion decision: what would be added to the requirements file, whether INSTALL.md
  and a Help text would be written, completeness afterwards. Nothing is installed and the delivery is not changed.
- Algorithm: top-level names of all absolute imports; excluded are the standard library, the delivery's own modules and
  directories, and imports in a `try` body whose handler catches the failure (`ImportError`, `ModuleNotFoundError`,
  `Exception`, `BaseException`, bare). Names map to distributions by a fixed table, otherwise by normalisation. For (a),
  declared = requirements files, `pip install` commands and project metadata anywhere in the delivery; for (b), declared =
  `requirements.txt` and `src/requirements.txt` only, without lines added by completion.
- Dependency: the standard-library list is that of the interpreter. Archived results: Python 3.11.

## C3 `analysis` - aggregates of the evaluation
- Input: `result.json` of every run (recorded: structural status, pipeline exit code, proof flags, cost, tokens);
  `functional.json` and `security_functional.json` per label (recorded oracle outcomes); code fragments; frame requests
  (output kind only); execution diagnoses.
- Output: per series: structural passes, exit 0, functional pass / checked, spread over repetitions, failure categories,
  uninvoked entry functions (C1), deferred proofs, tokens per frame kind, cost; per test; baselines; TEST-4 ablation;
  deliverable verdicts; detection table.
- Rules: checked = pass, fail or not_runnable (not_drivable is outside the domain). Detected = exit 3 and not functional
  pass; false alarm = exit 3 and functional pass; success signal = exit 0 with a valid proof that was not deferred.
- Limit: the ablation was run once per model on the freeze-2 code and is listed next to each series of that model.

## C4 `stats` - intervals and tests
- Input: the output of C3. Output: Wilson 95% intervals; two-sided Fisher exact p; Holm-Bonferroni adjusted p for the
  family of 14 comparisons and for the extended family of 18. Counts are derived, none is typed in.
- Algorithm: Fisher sums the probabilities of all tables with the same margins not more probable than the observed one
  (relative tolerance 1e-9 for ties). Holm: ascending p, factor m - rank, running maximum, capped at 1.

## C5 `verdict_facts` - facts for the defeasible verdicts
- Input: as C3. Output: one record and one line of ErgoAI ground facts per run (structural status, proof validity,
  critic severity, uninvoked entry, functional outcome).
- Rule: a program is uninvoked if the oracle recorded it as silent or C1 finds it so; then no functional outcome is
  asserted. The verdicts are derived by ErgoAI from these facts and the published rules, not by this module.

## C6 `gate_replay` - replay of the pre-execution governance gate
- Input: first frame request and first stack snapshot of a run; a knowledge base directory; ErgoAI 3.0.
- Output: the initial plan (action, input kinds, output kind, position); status `passed`, `violated` or `reasoner_error`
  and the violations (G1 contract, G2 data flow, G3 authority, G4 recovery coverage).
- Algorithm: the frame dispatched first, then the pending frames by descending sequence number, written as facts. All
  decision logic is in the knowledge base. A report without its closing line is an error, never a pass.
- Limit: a retrospective check of archived plans. The gate was not active when the runs were generated, so a
  successful replay is not an empirical validation of runtime governance.

## C7 `name_defects` - names that do not exist
- Input: the delivered application trees; optionally a directory of virtual environments with the libraries.
- Output: per run the defects by kind (local, cross-file, stdlib, external, undefined, syntax) and a summary table.
- Limit: a lower bound. Without the environments, external names are not judged and that column is not comparable.

## C8 `structural` - structural criterion
- Input: the delivered application; the entry of the test in the test suite; an execution record (recorded in `result.json`,
  or obtained with `execute`); optionally the recorded file count.
- Output: PASS or FAIL, and the reason of a static failure.
- Algorithm: file count against the minimum; at least two files if required; persistence code (a fixed list of text
  patterns) if required; the program starts: exit 0, or still running after 20 s with an open standard input that
  receives nothing.
- Limits: says nothing about behaviour. Executing a program can add files (bytecode, databases, logs), so the count of an
  archived delivery can exceed the recorded count, which was taken before the execution.

## C9 `functional` - functional oracles (TEST-1 to 6, 8)
- Input: the delivered application, the code fragment, the recorded frame statement where the oracle needs it.
- Output: pass, fail, not_runnable or not_drivable, with a one-line reason; the deliverable verdict (C2); the environment.
- Algorithm: a temporary copy is driven through standard input (`dialog_driver`), HTTP or a headless browser
  (`browser_probe`), in an environment built from its third-party imports (`app_env`). Criteria: the docstring of the module.
- Limits: a pass covers only the requirements the oracle exercises. Outcomes can depend on library versions, time limits
  and the host; the wording of an observation can also depend on the hash seed. Tested on
  Windows 11 with Python 3.11.9 only. TEST-4 needs Playwright and Google Chrome.
- Isolation: `sandbox_env` (README). A program that needs an outside service, a credential or another program cannot have it here; the
  original evaluation allowed it. The effect on the archived outcomes is in `standalone_equivalence/isolation.md`.

## C10 `security` - functional checks of the security tests (TEST-11, 12)
- Input, output and limits: as C9, plus the individual checks. Criteria: the docstring of the module.
- Limit: these checks exercise functions (round trip, token rotation, reuse, revocation). They are not a security audit.
- Known limitation, kept for comparability: on a command line only the command name `revoke` is tried, not `logout`; and tokens
  issued within one second can be equal in one program. One recorded verdict depends on both (`sensitivity_test12/`).

**C7 to C10 are separated, not independent.** C7, C9 and C10 are the original instruments with paths and settings made
parameters; C8 is rewritten from the original test runner. They run without the Prometheon implementation, but a design
error of the original instrument would be present here too. C1, C2 and C6 replace code of the implementation and were
written from its documented behaviour.

## Not part of this layer
- The generation driver and the provider calls: generation is not claimed to be reproducible.
- The extraction of Work Item status from the Work Item documents: the documents are not published; the extracted facts
  are part of the published knowledge base.
- The virtual environments of the delivered programs: they are built from the package index.
