# Comparison — TASK-007 / run_20261203T105711Z

## Scope and sources

**Published reference:** [Alexandrova et al., *Catalytic Mechanism and Performance of Computationally Designed Enzymes for Kemp Elimination*, JACS 130, 15907–15915 (2008)](https://doi.org/10.1021/ja804040s), Table 1; [full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC2680199/).

| Modeled system | Published ΔG‡ | Modeled here (reconstructed PDDG-PM3 QM/MM, AmberTools 24.8) | Published method |
| --- | --- | --- | --- |
| KE07 | **8.1 kcal mol⁻¹** | not yet computed | QM/MM Monte Carlo/FEP |
| KE10(V131N) | **13.5 kcal mol⁻¹** | not yet computed | QM/MM Monte Carlo/FEP |
| KE15 | **12.3 kcal mol⁻¹** | not yet computed | QM/MM Monte Carlo/FEP |
| KE16 | **Not determined** | not yet computed | QM/MM Monte Carlo/FEP |

## Current-condition comparison

| Stage | Required condition | Actual (run_20261203T105711Z) | Gap |
| --- | --- | --- | --- |
| Plan and receipts | Approved plan SHA `5c767402...`; 148 frozen inputs verified | Verified; launch authorization accepted (`receipt_v5`) | 0 |
| Sampling | 5 systems x 2 replicas x 169 windows | KE07/KE10(V131N) 169x2 complete; KE15 at 101x2; KE16 rep_00 at 1/169, rep_01 at 96/169; aqueous_acetate rep_00 at 12/169, rep_01 at 65/169 | Incomplete; sampling re-tracked through the running controller |
| Surface reconstruction | MBAR + connected path + bootstrap (50 replicates) | Not run; expected not bounded-feasible in session | All stages remain unavailable |
| Activation free energy | Reactant->product path barrier | Not computed; KE07 single-pass estimate (4.588 kcal/mol, `analysis_incomplete_model_estimate`) not usable | Not available |
| Numerical condition claim | `user_approved_reconstructed_models` | User-approved reconstructed Hamiltonian (AMBER 24.8 ff14SB, PDDG-PM3, TIP3P cap) | Not transferable to 2008 MCPRO/CM3P/OPLS-AA/TIP4P |

## What was produced

- Registered run record: `runs/TASK-007/run_20261203T105711Z/{run.json, run_manifest.json, input_manifest.json, workflow.md, resolved_config.json}`, config `CFG-TASK-007` + `resolved_config.json`.
- 1 retained artifact art001 (KE07 published design asset, TS-like LG1 PDB) — checksummed and readable in `results/TASK-007/run_20261203T105711Z/artifacts/`. The other 4 artifacts (approved plan, launch authorization, preproduction review receipt, tools inventory) are machine-specific receipts; they are recorded in the untracked local runtime copy and explicitly unavailable in retained records.
- Honest status of the live controller: KE07/KE10(V131N) fully sampled; KE15/KE16/aqueous_acetate partially sampled, still running.

## What is still missing (blocked)

- Surface reconstruction (MBAR + connected path + bootstrap): never run to completion; expected not bounded-feasible in session.
- KE15 / KE16 / KE10(V131N): no designed structures available; poses unvalidated.
- KE10(V131N): structural provenance unresolved.
- aqueous_acetate rep_00: originally `phase_active_timeout` in production of window_012 (sander "volume of ucell too big"). Re-queued from cached equilibration; not yet observed completing.
- Independent review: not run.
