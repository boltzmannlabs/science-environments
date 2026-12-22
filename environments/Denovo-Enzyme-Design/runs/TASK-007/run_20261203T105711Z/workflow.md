# Workflow — run_20261203T105711Z

Task: `TASK-007` ([Kemp elimination reaction-surface assessment](../../../tasks/TASK-007-kemp-qmmm/task.md))
SCI session: `20261203_105711_continuation_reconstructed_v1` (`task_007 continuation`)

## Objective and inputs

Calculation-only assessment of existing Kemp eliminases KE07, KE10(V131N), KE15 and KE16 (plus `aqueous_acetate` control): 2 replicas x 169 windows x 10,000 equilibration + 40,000 production steps each, umbrella sampling along the coupled proton-transfer / N-O ring-opening surface (R_NO x q) in AMBER 24.8 QM/MM (PDDG-PM3, ff14SB, 20A TIP3P cap), MBAR reconstruction. Chemically consistent reconstructed-model Hamiltonian, not a reproduction of the original MCPRO/CM3P/OPLS-AA/TIP4P condition.

The original recovery was blocked at 2026-12-03 (exact designed complexes for KE10(V131N), KE15 and KE16 absent; no original reactive input package). Under user-approved separate reconstruction, the recorded controller launches `specialized_qmmm_controller.py run` against the approved plan `5c767402fd71847a6e6ff881100a31ec422f457085a742a151b25e1f991f366e`.

## Performed steps

| Stage | Purpose | Tools / Source | Status |
| --- | --- | --- | --- |
| Structure recovery and provenance audit | Recovered four published design sequences, complete scaffold-relative mutation lists, KE07 published design asset (TS-like LG1 complex); KE10 label vs KE10(V131N) retained as provenance limitation | ToolUniverse EuropePMC receipt, native Nature supplement PDF/ZIP, local extraction | Completed; blocked on original inputs for 3/4 systems |
| Reconstruction plan freeze and independent pre-production review | User-approved reconstructed conditions (PDDG-PM3 + ff14SB/TIP3P cap); 148 frozen inputs; 5 systems; 2 replicas x 169 windows; preproduction review receipt_v5 accepted | Saved read-only audits (`preproduction_identity_audit_v5.json`, `preproduction_tests_v5.json`, `preproduction_review_receipt_v5.json`), plan.json, launch_authorization_v5.json | Completed |
| Sampling | `specialized_qmmm_controller.py run` (max 4 engines) across KE07/KE10(V131N)/KE15/KE16/aqueous_acetate | Local sander 24.8 (live controller) | In progress. KE07/KE10(V131N) complete; KE15 at window 101x2; KE16 rep_00 at window_001, rep_01 at window_096; aqueous_acetate rep_00 window_012, rep_01 window_065 |
| Surface reconstruction | MBAR + connected-path minimax barrier, bootstrap, replica/half-trajectory checks; 50 replicates | `bounded_stage_runner.py analysis` (fes_analysis.py) | Not run yet; expected not bounded-feasible in session |
| Independent review | Final review of metrics and diagnostics | `bounded_stage_runner.py review` | Not run yet |

## Configuration and results

- [Run configuration](../../../config/tasks/TASK-007.json)
- [Run metadata](run.json)
- [Input manifest](input_manifest.json)
- [Result report](../../../results/TASK-007/run_20261203T105711Z/REPORT.md)
- [Result provenance](../../../results/TASK-007/run_20261203T105711Z/provenance.json)
- [Run evaluation](../../../results/TASK-007/run_20261203T105711Z/evaluation.json)

## Notes

- The lowercase `results/task_007/` tree is the live source of truth for the running controller (absolute paths baked into plan.json); this run record is a publication copy.
- No activation free energy has been computed. Single-pass estimate for KE07 (4.588 kcal/mol, status `analysis_incomplete_model_estimate`, reason "No connected sampled reactant-to-product path", 134,862 native samples) exists from a prior relative-path analysis and is NOT usable for the declared numerical condition.
- KE10(V131N) has no independent binding validation; the reactive pose is imposed.
