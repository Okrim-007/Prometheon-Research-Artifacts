# WI-METHOD-0103 replay: governance gate over the archived initial stacks

Pipeline runs: 390; TEST-4 ablation runs: 10; runs without stack snapshot: 0.
Distinct initial stacks: 1; runs whose initial stack equals the plan of the current code (same frame ids): 400 of 400.

| Corpus | Stack | Runs | Status | Violations | Gate time (s) |
|---|---:|---:|---|---|---:|
| before | 1 | 400 | violated | G1 analyze_work_plan; G1 critique_module_design; G1 derive_synthesis_model; G1 generate_code_fragment; G1 generate_module_design; G4 entrypoint_not_invocable; G4 import_error; G4 module_design_structure_mismatch; G4 name_error; G4 runtime_error; G4 structure_mismatch; G4 syntax_error; G4 timeout; G4 type_error; G4 unknown | 1.91 |
| taxonomy | 1 | 400 | violated | G4 module_design_structure_mismatch; G4 unknown | 1.83 |
| after | 1 | 400 | passed | none | 1.81 |

Corpora: before = master before WI-METHOD-0103 (ae9bbe8); taxonomy = action contracts declared, recovery coverage only as the WI-METHOD-0090 taxonomy names it; after = corpus with WI-METHOD-0103.
